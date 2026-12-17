"""Adapter for ASEAN MCP v0.5.1 responses (see docs/ASEAN_MCP_CONTRACT.md).

The MCP returns a text block with JSON (structuredContent not reliable). This module decodes
it, validates the observed fields, keeps provenance and turns errors into typed exceptions.
It never fills nulls and never converts an error into a zero row.
"""
from __future__ import annotations
import json
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Any, Optional
from .audit import D

SUPPORTED_CATALOGS = {"0.5.1", "0.6.0"}   # 0.6.0: live-verified by ChatGPT on 2026-12-17 (DHC run)
SUPPORTED_CATALOG = "0.6.0"
FUNDAMENTAL_FIELDS = ("eps", "roe", "bvps", "net_income", "net_revenue_raw", "gross_profit_raw",
                      "total_assets_raw", "equity_raw", "operating_cf_raw")


class MCPError(RuntimeError):
    kind = "ERROR"

    def __init__(self, detail: dict):
        super().__init__(f"{self.kind}: {detail}")
        self.detail = detail


class MCPNoData(MCPError): kind = "NO_DATA"
class MCPInvalidArgument(MCPError): kind = "INVALID_ARGUMENT"
class MCPUnauthorized(MCPError): kind = "UNAUTHORIZED"
class MCPSchemaError(MCPError): kind = "SCHEMA"
class MCPConflictingError(MCPError):
    """Text block and structuredContent report different error codes. Both are kept; none is chosen."""
    kind = "CONFLICTING_ERRORS"
class SyntheticDataError(MCPError): kind = "SYNTHETIC"

_ERRORS = {"NO_DATA": MCPNoData, "INVALID_ARGUMENT": MCPInvalidArgument, "UNAUTHORIZED": MCPUnauthorized}


def _error_code(d) -> Optional[str]:
    if not isinstance(d, dict):
        return None
    for k in ("error", "error_code", "code"):
        if d.get(k):
            return str(d[k]).upper()
    return None


def decode(payload: Any, context: Optional[dict] = None) -> dict:
    """Accept a dict, a JSON string, or an MCP result {content:[{type:text}], structuredContent?, isError?}.

    Errors may appear in the text JSON, in structuredContent, or only as isError. Codes from every
    source are collected; if they disagree a MCPConflictingError carries all of them. The detail
    always includes the original payloads and any request context (tool, symbol, arguments)."""
    ctx = {k: v for k, v in (context or {}).items() if v is not None}
    if isinstance(payload, str):
        payload = json.loads(payload)
    if not isinstance(payload, dict):
        raise MCPSchemaError(dict(ctx, reason=f"unexpected payload type {type(payload).__name__}"))
    is_envelope = ("content" in payload or "structuredContent" in payload or "isError" in payload) \
        and "symbol" not in payload and "index" not in payload and "error" not in payload and "rows" not in payload
    if not is_envelope:
        code = _error_code(payload)
        if code:
            det = dict(ctx)
            det.update(payload)
            det.update(error=code, error_codes=[code])
            raise _ERRORS.get(code, MCPError)(det)
        return payload

    sc = payload.get("structuredContent")
    texts = [c.get("text", "") for c in payload.get("content") or [] if isinstance(c, dict) and c.get("type") == "text"]
    text_obj, text_raw = None, None
    if texts:
        try:
            text_obj = json.loads(texts[0])
        except json.JSONDecodeError:
            text_raw = texts[0]
    codes = {}
    if _error_code(text_obj):
        codes["text"] = _error_code(text_obj)
    if _error_code(sc):
        codes["structuredContent"] = _error_code(sc)
    if codes or payload.get("isError"):
        detail = dict(ctx)
        for src in (text_obj, sc):          # keep descriptive fields (source, warning, ...) without overwriting
            if isinstance(src, dict):
                for k, v in src.items():
                    detail.setdefault(k, v)
        detail.update({"error_codes": sorted(set(codes.values())) or ["TOOL_ERROR"], "error_sources": codes,
                       "is_error_flag": bool(payload.get("isError")),
                       "text_payload": text_obj if text_obj is not None else text_raw,
                       "structured_payload": sc})
        uniq = set(codes.values())
        if len(uniq) > 1:
            detail["error"] = "CONFLICTING_ERRORS"
            raise MCPConflictingError(detail)
        code = uniq.pop() if uniq else "TOOL_ERROR"
        detail["error"] = code
        raise _ERRORS.get(code, MCPError)(detail)
    if isinstance(sc, dict) and sc:
        return sc
    if text_obj is not None:
        return text_obj
    if text_raw is not None:
        raise MCPSchemaError(dict(ctx, reason="text content is not JSON", text=text_raw[:200]))
    raise MCPSchemaError(dict(ctx, reason="envelope without structuredContent or text"))


def _require(d: dict, keys, tool):
    missing = [k for k in keys if k not in d]
    if missing:
        raise MCPSchemaError({"tool": tool, "missing": missing})


def _guard_synthetic(d: dict, allow_synthetic: bool):
    if d.get("synthetic") is True and not allow_synthetic:
        raise SyntheticDataError({"source": d.get("source"), "reason": "synthetic payload cannot be evidence"})


@dataclass
class Provenance:
    tool: str
    source: str
    retrieved_at_utc: str
    as_of: Optional[str]
    synthetic: bool
    data_mode: Optional[str] = None
    extra: dict = field(default_factory=dict)

    def label(self) -> str:
        bits = [self.tool, self.source, f"retrieved {self.retrieved_at_utc}"]
        if self.data_mode:
            bits.append(self.data_mode)
        if self.synthetic:
            bits.append("SYNTHETIC")
        return " | ".join(bits)


def _prov(tool, d, **extra):
    return Provenance(tool, d.get("source", ""), d.get("retrieved_at_utc", ""), d.get("as_of"),
                      bool(d.get("synthetic")), d.get("data_mode"), extra)


@dataclass
class PriceSeries:
    symbol: str
    rows: list            # [(date, Decimal close_vnd)] ascending, completed sessions only
    excluded: list        # rows dropped (incomplete / after reference session)
    provenance: Provenance

    @property
    def reference(self):
        return self.rows[-1]


def parse_stock_price(payload, *, reference_session: date, allow_synthetic=False) -> PriceSeries:
    d = decode(payload)
    _require(d, ("symbol", "rows", "retrieved_at_utc"), "get_stock_price")
    _guard_synthetic(d, allow_synthetic)
    rows, excluded = [], []
    for r in d["rows"]:
        td = date.fromisoformat(r["trade_date"])
        v = r.get("close_vnd")
        if td > reference_session or v is None:
            excluded.append(r)
            continue
        rows.append((td, D(v)))
    rows.sort()
    if not rows:
        raise MCPNoData({"tool": "get_stock_price", "reason": "no completed session on/before reference"})
    return PriceSeries(d["symbol"], rows, excluded, _prov("get_stock_price", d, unit_note=d.get("unit_note")))


@dataclass
class FundamentalsResult:
    symbol: str
    frequency: str
    rows: list            # list of dict with Decimal|None values, ascending by period_end
    provenance: Provenance
    pit_eligible: bool
    publication_verified: bool
    cfo_status: Optional[str]
    field_mapping: dict
    warning: str

    def series(self, field_name):
        return [(r["period_end"], r[field_name]) for r in self.rows]


def parse_fundamentals(payload, *, require_pit=False, allow_synthetic=False) -> FundamentalsResult:
    d = decode(payload)
    _require(d, ("symbol", "rows", "data_mode", "frequency", "retrieved_at_utc"), "get_fundamentals")
    _guard_synthetic(d, allow_synthetic)
    if require_pit and not d.get("pit_eligible"):
        raise MCPError({"tool": "get_fundamentals", "reason": "point-in-time data required but pit_eligible=false",
                        "data_mode": d.get("data_mode")})
    rows = []
    for r in d["rows"]:
        row = {"period_end": date.fromisoformat(r["period_end"]),
               "publication_date": date.fromisoformat(r["publication_date"]) if r.get("publication_date") else None}
        for f in FUNDAMENTAL_FIELDS:
            row[f] = D(r.get(f))   # None stays None
        rows.append(row)
    rows.sort(key=lambda x: x["period_end"])
    return FundamentalsResult(d["symbol"], d["frequency"], rows,
                              _prov("get_fundamentals", d, financial_source=d.get("financial_source"),
                                    cfo_source=d.get("cfo_source"), date_basis=d.get("date_basis")),
                              bool(d.get("pit_eligible")), bool(d.get("publication_verified")),
                              d.get("cfo_status"), d.get("field_mapping") or {}, d.get("warning", ""))


@dataclass
class MultipleSeries:
    key: str
    rows: list            # [(date, pe|None, pb|None)]
    provenance: Provenance
    meta: dict = field(default_factory=dict)

    def on_or_before(self, day: date):
        cands = [r for r in self.rows if r[0] <= day]
        return cands[-1] if cands else None


def _mult_rows(rows):
    out = [(date.fromisoformat(r["trade_date"]), D(r.get("pe")), D(r.get("pb"))) for r in rows]
    return sorted(out)


def parse_valuation_history(payload, *, allow_synthetic=False) -> MultipleSeries:
    d = decode(payload)
    _require(d, ("symbol", "rows"), "get_valuation_history")
    _guard_synthetic(d, allow_synthetic)
    return MultipleSeries(d["symbol"], _mult_rows(d["rows"]), _prov("get_valuation_history", d))


def parse_index_valuation(payload, *, allow_synthetic=False) -> MultipleSeries:
    d = decode(payload)
    _require(d, ("index", "rows"), "get_index_valuation")
    _guard_synthetic(d, allow_synthetic)
    return MultipleSeries(d["index"], _mult_rows(d["rows"]), _prov("get_index_valuation", d),
                          {"missing_latest": d.get("missing_latest", []), "method": d.get("method"),
                           "historical_statistics": d.get("historical_statistics") or {}})


def parse_status(payload) -> dict:
    d = decode(payload)
    _require(d, ("version", "catalog_revision", "tool_count", "mode"), "pilot_status")
    d["compatible"] = str(d["catalog_revision"]) in SUPPORTED_CATALOGS
    return d


def parse_subscription(payload) -> dict:
    d = decode(payload)
    _require(d, ("plan", "live_tools"), "pilot_subscription")
    return d


def parse_sample_quote(payload) -> None:
    """Sample quotes are synthetic by contract; this refuses to turn them into evidence."""
    d = decode(payload)
    raise SyntheticDataError({"tool": "pilot_sample_quote", "symbol": d.get("symbol")})


def parse_bank_tool(payload, tool: str) -> dict:
    """Bank output fields are NOT verified (contract §3). Return decoded raw dict + provenance only."""
    d = decode(payload)
    _guard_synthetic(d, False)
    return {"raw": d, "provenance": _prov(tool, d), "verified_fields": False}


def load_snapshot_bundle(path) -> dict:
    """Load a saved evidence bundle ({data:[...], peer:[...]}) as captured by ChatGPT.
    Items are classified by shape; errors are kept, not dropped."""
    with open(path, encoding="utf-8") as fh:
        raw = json.load(fh)
    if isinstance(raw, list):
        return classify_items(raw)
    return classify_items(raw.get("data", []) + raw.get("peer", []))


def classify_items(items) -> dict:
    """Decode each item (plain JSON, MCP text block, structuredContent, JSON string) then classify.
    Errors are kept with their type and original detail."""
    out = {"prices": [], "fundamentals": [], "valuation": [], "index": [], "errors": []}
    for raw_item in items:
        ctx = None
        if isinstance(raw_item, dict) and "result" in raw_item and ("tool" in raw_item or "arguments" in raw_item):
            # recorded call: {"tool": ..., "arguments": {...}, "result": <MCP result>}
            args = raw_item.get("arguments") or {}
            ctx = {"tool": raw_item.get("tool"), "arguments": args,
                   "symbol": args.get("symbol") or args.get("index") or args.get("symbols")}
            raw_item = raw_item["result"]
        try:
            item = decode(raw_item, ctx)
        except MCPError as e:
            det = dict(e.detail) if isinstance(e.detail, dict) else {"detail": e.detail}
            det.setdefault("error", e.kind)
            det.setdefault("error_codes", [det["error"]])
            det["error_type"] = type(e).__name__
            out["errors"].append(det)
            continue
        except (ValueError, TypeError) as e:
            out["errors"].append({"error": "UNDECODABLE", "detail": str(e)})
            continue
        if "index" in item:
            out["index"].append(item)
        elif "field_mapping" in item or "frequency" in item:
            out["fundamentals"].append(item)
        elif item.get("rows") and "close_vnd" in item["rows"][0]:
            out["prices"].append(item)
        elif item.get("rows") and "pe" in item["rows"][0]:
            out["valuation"].append(item)
        else:
            out["errors"].append({"error": "UNRECOGNISED", "item_keys": sorted(item)})
    return out
