"""Research orchestration: MCP evidence + company disclosures + explicit assumptions -> audited model.

Ticker-agnostic. All company-specific numbers come from the inputs file and MCP payloads.
Anything not supplied becomes a recorded gap, never a default value.
"""
from __future__ import annotations
import json
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Optional
from . import mcp_adapter as A
from . import financial_metrics as M
from . import valuation as V
from . import forecasts as F
from .audit import Claim, Ledger, D
from .corporate_actions import (CorporateAction, post_action_shares_max, chain_theoretical_price,
                                chain_value_per_pre_action_share, is_pre_action)
from .normalize import SCALES

BN = Decimal(10) ** 9


@dataclass
class ResearchModel:
    inputs: dict
    ledger: Ledger = field(default_factory=Ledger)
    gaps: list = field(default_factory=list)          # (topic, detail)
    warnings: list = field(default_factory=list)
    sources: list = field(default_factory=list)       # provenance labels / URLs
    tables: dict = field(default_factory=dict)        # name -> {"header": [...], "rows": [[claim_name|str,...]]}
    series: dict = field(default_factory=dict)        # chart data
    compat: list = field(default_factory=list)        # MCP incompatibilities observed this run
    blocked: list = field(default_factory=list)       # analyses not run and why
    synthetic: bool = False
    source_errors: list = field(default_factory=list)   # raw MCP error details (audit appendix only)

    def claim(self, name, value, unit, period, kind, provenance, formula="", notes=""):
        prov = tuple(provenance) if isinstance(provenance, (list, tuple)) else (provenance,)
        prov = tuple(p for p in prov if p and str(p).strip())
        return self.ledger.add(Claim(name, None if value is None else D(value), unit, period, kind, prov, formula, notes))

    def v(self, name):
        return self.ledger.get(name).value


def _q_label(d: date) -> str:
    return f"Q{(d.month - 1) // 3 + 1}/{d.year}"


def build(bundle: dict, inputs: dict, *, allow_synthetic=False) -> ResearchModel:
    m = ResearchModel(inputs)
    tk = inputs["ticker"]
    ref = date.fromisoformat(inputs["reference_session"])
    rdate = date.fromisoformat(inputs["research_date"])

    # ---------- MCP errors: analyst-facing explanation in gaps, raw codes kept for the appendix ----------
    for e in bundle.get("errors", []):
        m.source_errors.append(e)
        m.gaps.append(("Nguồn dữ liệu", explain_source_error(e)))

    # ---------- price ----------
    price_items = [p for p in bundle["prices"] if p["symbol"] == tk]
    if not price_items:
        raise A.MCPNoData({"ticker": tk, "reason": "no price payload"})
    ps = A.parse_stock_price(price_items[0], reference_session=ref, allow_synthetic=allow_synthetic)
    pl = ps.provenance.label()
    m.sources.append(pl)
    ref_day, price = ps.reference
    if ref_day != ref:
        m.warnings.append(f"Phiên tham chiếu yêu cầu {ref} nhưng phiên đã đóng gần nhất là {ref_day}.")
    m.claim("price.ref", price, "VND", str(ref_day), "actual", pl, "close_vnd at reference session")
    m.claim("price.sessions", len(ps.rows), "phiên", f"{ps.rows[0][0]}..{ref_day}", "actual", pl,
            "completed sessions on/before reference", f"loại {len(ps.excluded)} dòng sau phiên tham chiếu")
    closes = [c for _, c in ps.rows]
    m.claim("price.high", max(closes), "VND", "window", "derived", pl, "max(close)")
    m.claim("price.low", min(closes), "VND", "window", "derived", pl, "min(close)")
    m.series["price"] = [(d.isoformat(), float(c)) for d, c in ps.rows]

    # ---------- fundamentals ----------
    fq = fy = None
    for f in bundle["fundamentals"]:
        if f["symbol"] != tk:
            continue
        r = A.parse_fundamentals(f, allow_synthetic=allow_synthetic)
        if r.frequency == "Q":
            fq = r
        elif r.frequency == "Y":
            fy = r
        m.sources.append(r.provenance.label())
        freq_vi = "theo quý" if r.frequency == "Q" else "theo năm"
        if r.provenance.data_mode == "LATEST_SNAPSHOT":
            m.warnings.append(f"Số liệu tài chính {freq_vi} từ nguồn thị trường là bản cập nhật mới nhất; ngày công bố "
                              "chưa được xác minh, nên chỉ dùng cho phân tích hiện tại, không dùng để kiểm định lịch sử.")
        for fname, upstream in r.field_mapping.items():
            if upstream is None:
                m.gaps.append(("Số liệu tài chính", f"{FIELD_VI.get(fname, fname)} chưa có trong nguồn dữ liệu thị "
                                                  "trường; dùng BCTC nếu được cung cấp."))
        if r.cfo_status and r.cfo_status != "AVAILABLE":
            m.gaps.append(("Số liệu tài chính", f"Lưu chuyển tiền từ HĐKD {freq_vi} chỉ có một phần trong nguồn dữ "
                                              "liệu thị trường; dùng BCTC cho dòng tiền."))
    if fq is None:
        m.blocked.append(("Kết quả theo quý", "MCP không trả get_fundamentals Q"))
    else:
        _quarterly(m, fq, rdate)
    if fy is not None:
        for row in fy.rows:
            y = row["period_end"].year
            if row["net_revenue_raw"] is not None:
                m.claim(f"fy.revenue.{y}", row["net_revenue_raw"] / BN, "tỷ VND", f"FY{y}", "actual",
                        fy.provenance.label(), "NET_REV")
            if row["net_income"] is not None:
                m.claim(f"fy.ni.{y}", row["net_income"] / BN, "tỷ VND", f"FY{y}", "actual",
                        fy.provenance.label(), "NET_INC")

    # ---------- company disclosures (primary statements supplied by analyst) ----------
    for disc in inputs.get("company_disclosures", []):
        val = None if disc.get("value") is None else D(disc["value"]) * SCALES[disc["unit"]] / BN
        pub = disc.get("published_on")
        if pub and date.fromisoformat(pub) > rdate:
            raise ValueError(f"look-ahead: {disc['field']} published {pub} after research date {rdate}")
        m.claim(f"disc.{disc['field']}", val, "tỷ VND", disc["period"], "actual", disc["source"],
                disc.get("label", disc["field"]), disc.get("note", ""))
        m.sources.append(disc["source"])
    _balance_and_cash(m)
    _reconcile(m)

    # ---------- shares & corporate actions ----------
    sh = inputs.get("shares")
    acts = [CorporateAction(date.fromisoformat(a["record_date"]),
                            date.fromisoformat(a["ex_date"]) if a.get("ex_date") else None,
                            date.fromisoformat(a["payment_date"]) if a.get("payment_date") else None,
                            D(a.get("bonus_ratio", 0)), D(a.get("cash_per_share", 0)), a.get("source", ""))
            for a in inputs.get("corporate_actions", [])]
    pending = [a for a in acts if is_pre_action(ref, a)]
    if sh is None:
        m.blocked.append(("Định giá theo cổ phiếu", "thiếu số cổ phiếu lưu hành (MCP không cung cấp)"))
        shares_val = None
    else:
        m.claim("shares.pre", sh["pre_action"], "cp", sh.get("as_of", ""), "actual", sh["source"])
        shares_val = int(sh["pre_action"])
        pending.sort(key=lambda a: a.record_date)
        for i, a in enumerate(pending):
            shares_val = post_action_shares_max(shares_val, a.bonus_ratio)
            m.claim(f"ca.{i}.terp", chain_theoretical_price(price, pending[:i + 1]), "VND", str(a.record_date), "derived",
                    (a.source, pl), "(P - cash)/(1 + bonus), áp dụng tuần tự theo ngày đăng ký",
                    "Minh họa lý thuyết, không phải giá giao dịch tương lai")
            m.claim(f"ca.{i}.bonus", a.bonus_ratio * 100, "%", str(a.record_date), "actual", a.source)
            m.claim(f"ca.{i}.cash", a.cash_per_share, "VND/cp", str(a.payment_date or ""), "actual", a.source)
        m.claim("shares.post", shares_val, "cp", "sau sự kiện", "derived", sh["source"],
                "pre x (1+bonus), làm tròn xuống", "Tối đa; làm tròn cổ phiếu lẻ có thể giảm số thực tế")
    m.inputs["_pending_actions"] = pending

    # ---------- forecast ----------
    fc = inputs.get("forecast")
    if not fc:
        m.blocked.append(("Dự phóng", "không có giả định dự phóng"))
    else:
        actual_years = [int(k.split(".")[-1]) for k in m.ledger.claims if k.startswith("fy.ni.")]
        F.check_no_overlap(actual_years, [int(y) for y in fc["years"]])
        fc_kind = fc.get("kind", "assumption")   # "assumption" (independent), "forecast" or "broker_estimate"
        if fc_kind not in ("assumption", "forecast", "broker_estimate"):
            raise ValueError(f"forecast.kind must be assumption|forecast|broker_estimate, got {fc_kind!r}")
        rows = []
        for y, vals in sorted(fc["years"].items()):
            for k in ("revenue", "net_income", "gross_margin"):
                if vals.get(k) is not None:
                    unit = "%" if k == "gross_margin" else "tỷ VND"
                    v = D(vals[k]) * 100 if k == "gross_margin" else D(vals[k])
                    m.claim(f"fc.{k}.{y}", v, unit, f"FY{y}F", fc_kind,
                            fc["source"], "input assumption", fc.get("note", ""))
            rows.append([f"FY{y}F", f"fc.revenue.{y}", f"fc.net_income.{y}", f"fc.gross_margin.{y}"])
        m.tables["forecast"] = {"header": ["Năm", "Doanh thu (tỷ)", "LNST (tỷ)", "Biên LN gộp (%)"], "rows": rows}

    # ---------- valuation ----------
    _valuation(m, price, shares_val, pending, pl)

    # ---------- relative valuation ----------
    _relative(m, bundle, tk, ref, allow_synthetic)
    m.synthetic = allow_synthetic and any('SYNTHETIC' in x for x in m.sources)

    # ---------- sensitivities ----------
    for i, s in enumerate(inputs.get("sensitivities", [])):
        if s["type"] == "input_cost":
            v = F.commodity_gp_sensitivity(s["volume_t"], s["coefficient"], s["shock_usd_per_t"], s["fx"]) / BN
        elif s["type"] == "asp":
            v = F.asp_gp_sensitivity(s["volume_t"], s["shock_vnd_per_kg"]) / BN
        else:
            m.gaps.append(("Độ nhạy", f"loại độ nhạy chưa hỗ trợ: {s['type']}"))
            continue
        m.claim(f"sens.{i}", v, "tỷ VND", "năm, sản lượng cố định", "derived", s["source"], s["formula_label"],
                "Trước tác động chuyển giá/bù trừ")
    return m


def _quarterly(m: ResearchModel, fq, rdate):
    lab = fq.provenance.label()
    rows = []
    by_end = {r["period_end"]: r for r in fq.rows}
    for r in fq.rows:
        if r["publication_date"] and r["publication_date"] > rdate:
            raise ValueError("look-ahead in fundamentals")
        q = _q_label(r["period_end"])
        rev = None if r["net_revenue_raw"] is None else r["net_revenue_raw"] / BN
        ni = None if r["net_income"] is None else r["net_income"] / BN
        m.claim(f"q.rev.{q}", rev, "tỷ VND", q, "actual", lab, "NET_REV")
        m.claim(f"q.ni.{q}", ni, "tỷ VND", q, "actual", lab, "NET_INC")
        nm = M.margin(ni, rev)
        m.claim(f"q.nm.{q}", None if nm is None else nm * 100, "%", q, "derived", lab, "NET_INC/NET_REV")
        prev = by_end.get(date(r["period_end"].year - 1, r["period_end"].month, r["period_end"].day))
        yoy = None
        if prev and prev["net_income"] is not None and ni is not None:
            g = M.growth(ni, prev["net_income"] / BN)
            yoy = None if g is None else g * 100
        m.claim(f"q.ni_yoy.{q}", yoy, "%", q, "derived", lab, "NI/NI(t-4)-1")
        m.claim(f"q.eps.{q}", r["eps"], "VND (nguồn)", q, "actual", lab, "EPS (định nghĩa nguồn chưa xác minh)")
        m.claim(f"q.roe.{q}", None if r["roe"] is None else r["roe"] * 100, "%", q, "actual", lab, "ROE nguồn")
        rows.append([q, f"q.rev.{q}", f"q.ni.{q}", f"q.nm.{q}", f"q.ni_yoy.{q}", f"q.eps.{q}", f"q.roe.{q}"])
    m.tables["quarterly"] = {"header": ["Quý", "DT thuần (tỷ)", "LNST (tỷ)", "Biên LN ròng %", "LNST YoY %",
                                        "EPS nguồn", "ROE nguồn %"], "rows": rows}
    m.series["quarterly"] = [(r[0], m.v(r[1]), m.v(r[2])) for r in rows]

    _ytd_ttm(m, fq, lab)


def _qidx(d: date) -> int:
    return d.year * 4 + (d.month - 1) // 3


def required_windows(last: date) -> dict:
    """Earliest period_end each calculation needs, for a latest quarter ending `last`."""
    return {"ytd": date(last.year, 3, 31),
            "ytd_yoy": date(last.year - 1, 3, 31),
            "ttm": _qend(_qidx(last) - 3),
            "quarter_yoy": _qend(_qidx(last) - 4)}


def _qend(idx: int) -> date:
    y, q = divmod(idx, 4)
    return {0: date(y, 3, 31), 1: date(y, 6, 30), 2: date(y, 9, 30), 3: date(y, 12, 31)}[q]


def _ytd_ttm(m: ResearchModel, fq, lab):
    """Current YTD, prior-year YTD comparison and TTM are independent calculations."""
    by_q = {_qidx(r["period_end"]): r for r in fq.rows}
    last = fq.rows[-1]["period_end"]
    li = _qidx(last)
    win = required_windows(last)
    nq = (last.month - 1) // 3 + 1
    lbl = f"{3 * nq}M{last.year}"
    cur_idx = [li - k for k in range(nq)]
    prev_idx = [i - 4 for i in cur_idx]

    # 1) current YTD: all quarters of the current year up to the latest one
    if all(i in by_q for i in cur_idx):
        for key, fld in (("rev", "net_revenue_raw"), ("ni", "net_income")):
            vals = [by_q[i][fld] for i in cur_idx]
            if None in vals:
                m.gaps.append(("Lũy kế năm", f"{FIELD_VI.get(fld, fld)} thiếu ít nhất một quý trong {lbl}; không tính lũy kế."))
                continue
            m.claim(f"ytd.{key}", sum(vals) / BN, "tỷ VND", lbl, "derived", lab, f"tổng {nq} quý")
            # 2) prior-year comparison: optional, needs the same quarters one year earlier
            if all(i in by_q for i in prev_idx) and None not in [by_q[i][fld] for i in prev_idx]:
                g = M.growth(sum(vals) / BN, sum(by_q[i][fld] for i in prev_idx) / BN)
                m.claim(f"ytd.{key}_yoy", None if g is None else g * 100, "%", lbl, "derived", lab, "YTD/YTD(t-1)-1")
        if not all(i in by_q for i in prev_idx):
            m.gaps.append(("Lũy kế năm", f"Chưa có số liệu cùng kỳ năm trước nên chưa so sánh tăng trưởng lũy kế; "
                                         f"cần dữ liệu quý từ {win['ytd_yoy']:%d/%m/%Y}."))
    else:
        m.gaps.append(("Lũy kế năm", f"Thiếu quý trong năm {last.year}; cần dữ liệu quý từ {win['ytd']:%d/%m/%Y}."))

    # 3) TTM: four consecutive quarters ending at the latest quarter
    ttm_idx = [li - k for k in range(4)]
    if all(i in by_q for i in ttm_idx) and None not in [by_q[i]["net_income"] for i in ttm_idx]:
        m.claim("ttm.ni", sum(by_q[i]["net_income"] for i in ttm_idx) / BN, "tỷ VND", f"TTM {_q_label(last)}",
                "derived", lab, "tổng 4 quý liên tiếp gần nhất")
    else:
        m.gaps.append(("LNST 4 quý", f"Chưa đủ 4 quý liên tiếp có LNST; cần dữ liệu quý từ {win['ttm']:%d/%m/%Y}."))


def _balance_and_cash(m: ResearchModel):
    g = lambda k: m.ledger.claims.get(f"disc.{k}")
    cfo, capex = g("cfo"), g("capex_cash")
    if cfo and capex and (cfo.period != capex.period or None in (cfo.value, capex.value)):
        m.gaps.append(("Dòng tiền", "CFO và capex lệch kỳ hoặc null; không tính FCF"))
    elif cfo and capex:
        m.claim("calc.fcf", M.simple_fcf(cfo.value, capex.value), "tỷ VND", cfo.period, "derived",
                (cfo.provenance + capex.provenance), "CFO - capex tiền mặt", "FCF đơn giản, chưa trừ lãi vay/cổ tức")
    else:
        m.gaps.append(("Dòng tiền", "thiếu CFO hoặc capex từ BCTC; không tính FCF"))
    parts = [g(k) for k in ("cash", "st_investments", "st_debt")]
    if all(p and p.value is not None for p in parts) and len({p.period for p in parts}) == 1:
        lt = g("lt_debt")
        prov = sum((p.provenance for p in parts), ())
        if lt and lt.value is not None and lt.period == parts[0].period:
            m.claim("calc.net_cash", M.net_cash(parts[0].value, parts[1].value, parts[2].value, lt.value),
                    "tỷ VND", parts[0].period, "derived", prov + lt.provenance,
                    "tiền + ĐTNH - nợ vay NH - nợ vay DH", "Proxy thanh khoản; không phải toàn bộ là tiền tự do")
        else:
            m.claim("calc.net_cash_st", M.net_cash(parts[0].value, parts[1].value, parts[2].value),
                    "tỷ VND", parts[0].period, "derived", prov, "tiền + ĐTNH - nợ vay NH",
                    "Chỉ trừ nợ vay ngắn hạn; nợ vay dài hạn chưa được cung cấp")
            m.gaps.append(("Bảng cân đối", "thiếu nợ vay dài hạn: chỉ tính tiền ròng trừ nợ ngắn hạn, "
                                          "không phải tiền ròng đầy đủ"))
    elif any(parts):
        m.gaps.append(("Bảng cân đối", "thiếu hoặc lệch kỳ giữa tiền, ĐTNH, nợ vay NH: không tính tiền ròng"))
    rev, gp = g("revenue_ytd"), g("gross_profit_ytd")
    if rev and gp:
        gm = M.margin(gp.value, rev.value) if rev.period == gp.period else None
        if gm is None:
            m.gaps.append(("Biên LN gộp", "doanh thu/LN gộp thiếu, bằng 0 hoặc lệch kỳ"))
        else:
            m.claim("calc.gm_ytd", gm * 100, "%", rev.period, "derived", rev.provenance + gp.provenance,
                    "LN gộp / DT thuần")


def _reconcile(m: ResearchModel, tol=Decimal("0.002")):
    """MCP YTD sums vs company statements."""
    pairs = (("ytd.rev", "disc.revenue_ytd"), ("ytd.ni", "disc.ni_ytd"))
    for a, b in pairs:
        ca, cb = m.ledger.claims.get(a), m.ledger.claims.get(b)
        if not (ca and cb) or ca.value is None or cb.value is None:
            continue
        if ca.period != cb.period:
            m.gaps.append(("Đối chiếu", f"{a} kỳ {ca.period} khác {b} kỳ {cb.period}; không đối chiếu"))
            continue
        if cb.value == 0:
            m.gaps.append(("Đối chiếu", f"{b} bằng 0; không tính chênh lệch tương đối"))
            continue
        diff = abs(ca.value - cb.value) / abs(cb.value)
        status = "khớp" if diff <= tol else "LỆCH"
        m.claim(f"recon.{a}", diff * 100, "%", ca.period, "derived", ca.provenance + cb.provenance,
                f"|MCP - BCTC| / BCTC", status)
        if status != "khớp":
            m.warnings.append(f"Đối chiếu {a}: MCP lệch BCTC {diff:.2%}")


def _valuation(m: ResearchModel, price, shares, pending, pl):
    """Each method is evaluated independently; a missing input blocks only that method."""
    val = m.inputs.get("valuation", {})
    if shares is None:
        for lab in ("Định giá P/E", "EV/EBITDA", "DCF FCFF"):
            m.blocked.append((lab, "thiếu số cổ phiếu lưu hành"))
        return
    ref = m.inputs["reference_session"]
    act_src = tuple(a.source for a in pending) or ("không có sự kiện chờ",)

    def per_share_claims(key, post, src, formula):
        m.claim(f"{key}.post", post, "VND/cp", "sau sự kiện" if pending else ref, "derived", src, formula)
        incl = chain_value_per_pre_action_share(post, pending) if pending else post
        m.claim(f"{key}.incl", incl, "VND/cp trước quyền", ref, "derived", act_src + (pl,),
                "post x (1+thưởng) + cổ tức tiền, tuần tự" if pending else "không có sự kiện chờ")
        m.claim(f"{key}.upside", V.upside(incl, price) * 100, "%", ref, "derived", pl, "giá trị/giá tham chiếu - 1",
                "Không phải xác suất hay lợi nhuận đảm bảo")

    # ---- P/E ----
    pe = val.get("pe")
    if not pe:
        m.blocked.append(("Định giá P/E", "chưa cung cấp giả định P/E"))
    else:
        fc = m.inputs.get("forecast", {}).get("years", {})
        weights = {str(y): w for y, w in pe["weights"].items()}
        rows, kinds = [], set()
        for s_ in pe.get("scenarios") or []:
            name = s_["name"]
            basis = earnings_basis(s_)
            if basis is None:
                m.blocked.append((f"Kịch bản {name}", "chưa khai báo cơ sở LNST (earnings_basis: own | base)"))
                continue
            if basis == "own":
                if not s_.get("net_income"):
                    m.blocked.append((f"Kịch bản {name}", "khai báo LNST riêng của kịch bản nhưng chưa cung cấp số liệu"))
                    continue
                kind, earn = "earnings_scenario", {str(k): v for k, v in s_["net_income"].items()}
                esrc = s_.get("source", "independent_assumption")
            else:
                kind, earn = "multiple_sensitivity", {y: fc.get(y, {}).get("net_income") for y in weights}
                esrc = m.inputs.get("forecast", {}).get("source", "forecast")
            if any(earn.get(y) is None for y in weights):
                m.blocked.append((f"Kịch bản {name}", "thiếu LNST cho năm có trọng số"))
                continue
            ni = V.normalised_earnings({y: D(earn[y]) * BN for y in weights}, weights)
            if ni <= 0:
                m.blocked.append((f"Kịch bản {name}", "LN chuẩn hóa không dương; P/E không có ý nghĩa"))
                continue
            kinds.add(kind)
            k = f"val.pe.{name}"
            m.claim(f"{k}.earn", ni / BN, "tỷ VND", "chuẩn hóa", "assumption", esrc,
                    " + ".join(f"{w}x{y}F" for y, w in weights.items()),
                    "LNST cơ sở (độ nhạy bội số)" if kind == "multiple_sensitivity" else "LNST riêng của kịch bản")
            m.claim(f"{k}.mult", s_["multiple"], "x", "giả định", "assumption", s_.get("source", "independent_assumption"))
            per_share_claims(k, V.pe_target(ni, shares, s_["multiple"]), esrc, "LN chuẩn hóa / cp sau sự kiện x P/E")
            rows.append([name, BASIS_VI[basis], f"{k}.earn", f"{k}.mult", f"{k}.post", f"{k}.incl", f"{k}.upside"])
        if rows:
            m.tables["pe"] = {"header": ["Trường hợp", "Cơ sở LNST", "LN chuẩn hóa (tỷ)", "P/E (x)", "Giá trị sau quyền",
                                         "Tương đương trước quyền", "Chênh lệch %"], "rows": rows,
                              "mode": "multiple_sensitivity" if kinds == {"multiple_sensitivity"} else
                                      ("earnings_scenario" if kinds == {"earnings_scenario"} else "mixed")}

    # ---- EV/EBITDA and DCF: same EV -> equity bridge ----
    for key, label in (("ev_ebitda", "EV/EBITDA"), ("dcf", "DCF FCFF")):
        cfg = val.get(key)
        if not cfg or not cfg.get("inputs_complete"):
            m.blocked.append((label, (cfg or {}).get("blocked_reason", "chưa cung cấp đầu vào")))
            continue
        missing = [f for f in ("net_debt_bn", "minorities_bn") if cfg.get(f) is None]
        if missing:
            m.blocked.append((label, f"thiếu cầu nối EV→vốn chủ: {', '.join(missing)} (không mặc định bằng 0)"))
            continue
        src = cfg["source"]
        vd = cfg.get("valuation_date")
        if not vd:
            m.blocked.append((label, "chưa khai báo ngày định giá (valuation_date)"))
            continue
        nd, mi = D(cfg["net_debt_bn"]), D(cfg["minorities_bn"])
        sh_bn = Decimal(shares) / BN
        if key == "ev_ebitda":
            ev = D(cfg["ebitda_bn"]) * D(cfg["multiple"])
            post = V.ev_ebitda_target(D(cfg["ebitda_bn"]), cfg["multiple"], nd, mi, sh_bn)
            m.claim("val.ev_ebitda.ebitda", D(cfg["ebitda_bn"]), "tỷ VND", vd, "assumption", src, "EBITDA")
            m.claim("val.ev_ebitda.mult", cfg["multiple"], "x", vd, "assumption", src, "EV/EBITDA")
        else:
            term = None
            if cfg.get("terminal_roic"):
                term = V.terminal_fcff_from_roic(D(cfg["nopat_next_bn"]), cfg["g"], cfg["terminal_roic"])
            r = V.fcff_dcf([D(x) for x in cfg["fcff_bn"]], cfg["wacc"], cfg["g"], nd, sh_bn, minorities=mi,
                           terminal_fcff=term, mid_year=bool(cfg.get("mid_year")))
            ev, post = r.ev, r.per_share
            m.claim("val.dcf.pv_explicit", r.pv_explicit, "tỷ VND", vd, "derived", src, "Σ FCFF/(1+WACC)^t")
            m.claim("val.dcf.pv_terminal", r.pv_terminal, "tỷ VND", vd, "derived", src, "TV/(1+WACC)^N")
            m.claim("val.dcf.tv_share", r.terminal_share * 100, "%", vd, "derived", src, "PV(TV)/EV")
            m.claim("val.dcf.wacc", D(cfg["wacc"]) * 100, "%", vd, "assumption", src, "WACC")
            m.claim("val.dcf.g", D(cfg["g"]) * 100, "%", vd, "assumption", src, "tăng trưởng dài hạn g")
            if cfg.get("terminal_roic"):
                m.claim("val.dcf.roic", D(cfg["terminal_roic"]) * 100, "%", vd, "assumption", src, "ROIC dài hạn")
        k = f"val.{key}"
        m.claim(f"{k}.ev", ev, "tỷ VND", vd, "derived", src, "giá trị doanh nghiệp")
        m.claim(f"{k}.net_debt", nd, "tỷ VND", vd, "assumption", src, "trừ: nợ ròng")
        m.claim(f"{k}.minorities", mi, "tỷ VND", vd, "assumption", src, "trừ: lợi ích CĐ không kiểm soát")
        m.claim(f"{k}.equity", ev - nd - mi, "tỷ VND", vd, "derived", src,
                "EV - nợ ròng - CĐ thiểu số", "Giá trị vốn chủ thuộc cổ đông công ty mẹ")
        m.claim(f"{k}.shares", shares, "cp", "sau sự kiện" if pending else vd, "derived", m.ledger.get("shares.pre").provenance,
                "số cổ phiếu dùng làm mẫu số")
        per_share_claims(k, post, src, "vốn chủ / cp sau sự kiện")


def _relative(m: ResearchModel, bundle, tk, ref, allow_synthetic=False):
    rows = []
    for item in bundle["valuation"]:
        s = A.parse_valuation_history(item, allow_synthetic=allow_synthetic)
        pt = s.on_or_before(ref)
        if pt is None:
            m.gaps.append(("P/E, P/B", f"{s.key}: chưa có số liệu đến ngày {ref:%d/%m/%Y}."))
            continue
        m.sources.append(s.provenance.label())
        m.claim(f"rel.{s.key}.pe", pt[1], "x", str(pt[0]), "actual", s.provenance.label(), "P/E nguồn")
        m.claim(f"rel.{s.key}.pb", pt[2], "x", str(pt[0]), "actual", s.provenance.label(), "P/B nguồn")
        rows.append([s.key + (" (cổ phiếu phân tích)" if s.key == tk else ""), f"rel.{s.key}.pe", f"rel.{s.key}.pb", str(pt[0])])
        if s.key == tk:
            m.series["pe"] = [(d.isoformat(), None if pe is None else float(pe)) for d, pe, _ in s.rows if d <= ref]
    for item in bundle["index"]:
        s = A.parse_index_valuation(item, allow_synthetic=allow_synthetic)
        pt = s.on_or_before(ref)
        m.sources.append(s.provenance.label())
        if pt:
            m.claim(f"rel.{s.key}.pe", pt[1], "x", str(pt[0]), "actual", s.provenance.label(), "P/E chỉ số")
            m.claim(f"rel.{s.key}.pb", pt[2], "x", str(pt[0]), "actual", s.provenance.label(), "P/B chỉ số")
            rows.append([s.key, f"rel.{s.key}.pe", f"rel.{s.key}.pb", str(pt[0])])
        if s.meta.get("missing_latest"):
            m.gaps.append((s.key, f"Chưa có {', '.join(FIELD_VI.get(x, x) for x in s.meta['missing_latest'])} của chỉ số."))
        if not s.meta.get("historical_statistics"):
            m.gaps.append((s.key, "Chưa có thống kê định giá lịch sử của chỉ số (trung bình, phân vị)."))
    for p in m.inputs.get("peers", []):
        if not any(r[0].startswith(p) for r in rows):
            m.gaps.append(("So sánh ngang ngành", f"{p}: chưa có số liệu định giá đã xác minh; không đưa vào so sánh "
                                                "và không dùng số liệu thay thế."))
    m.tables["relative"] = {"header": ["Mã / chỉ số", "P/E (x)", "P/B (x)", "Ngày"], "rows": rows}
    # EPS-definition probe: price / source P/E vs MCP EPS
    pe = m.ledger.claims.get(f"rel.{tk}.pe")
    if pe and pe.value and pe.value > 0:
        m.claim("probe.eps_implied", m.v("price.ref") / pe.value, "VND", pe.period, "derived", pe.provenance,
                "giá / P/E nguồn", "Dùng để kiểm tra định nghĩa EPS nguồn")


def load_inputs(path) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


FIELD_VI = {"gross_profit_raw": "Lợi nhuận gộp", "equity_raw": "Vốn chủ sở hữu", "operating_cf_raw": "Lưu chuyển tiền HĐKD",
            "net_income": "LNST", "net_revenue_raw": "Doanh thu thuần", "eps": "EPS", "roe": "ROE",
            "total_assets_raw": "Tổng tài sản", "bvps": "Giá trị sổ sách/cp"}
BASIS_VI = {"own": "LNST riêng của kịch bản", "base": "LNST cơ sở"}
ERROR_VI = {
    "NO_DATA": "nguồn dữ liệu không có số liệu đã xác minh",
    "INVALID_ARGUMENT": "yêu cầu dữ liệu không hợp lệ hoặc mã không được hỗ trợ",
    "UNAUTHORIZED": "chưa được cấp quyền truy cập dữ liệu",
    "TOOL_ERROR": "nguồn dữ liệu báo lỗi",
    "SCHEMA": "dữ liệu trả về không đúng định dạng mong đợi",
}


def explain_source_error(e: dict) -> str:
    sym = e.get("symbol") or (e.get("arguments") or {}).get("symbol") or e.get("index")
    who = f"{sym}: " if sym else ""
    codes = e.get("error_codes") or [e.get("error")]
    if e.get("error") == "CONFLICTING_ERRORS" or len(set(codes)) > 1:
        why = "nguồn dữ liệu trả về thông tin lỗi không nhất quán (" + "; ".join(ERROR_VI.get(c, "lỗi khác") for c in codes) + ")"
    else:
        why = ERROR_VI.get(codes[0], "nguồn dữ liệu báo lỗi")
    return f"{who}{why}; không sử dụng dữ liệu này và không điền số liệu thay thế. Mã lỗi gốc ở Phụ lục C."


def earnings_basis(s: dict):
    """Resolve 'own' | 'base' from earnings_basis (preferred) or legacy use_base_earnings. Contradictions raise."""
    b = s.get("earnings_basis")
    legacy = s.get("use_base_earnings")
    if b is not None and b not in ("own", "base"):
        raise ValueError(f"scenario {s.get('name')!r}: earnings_basis must be 'own' or 'base', got {b!r}")
    if b == "own" and legacy:
        raise ValueError(f"scenario {s.get('name')!r}: earnings_basis='own' contradicts use_base_earnings=true")
    if (b == "base" or legacy) and s.get("net_income"):
        raise ValueError(f"scenario {s.get('name')!r}: base earnings declared but own net_income also given")
    if b == "base" and legacy is False:
        raise ValueError(f"scenario {s.get('name')!r}: earnings_basis='base' contradicts use_base_earnings=false")
    if b:
        return b
    if legacy:
        return "base"
    if s.get("net_income"):
        return "own"
    return None
