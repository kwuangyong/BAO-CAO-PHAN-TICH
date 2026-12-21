#!/usr/bin/env python3
"""Tải báo cáo tài chính theo quý của một mã từ CafeF, lưu JSON có ghi nguồn.

Dùng:  python3 scripts/fetch_cafef.py ACV
Ra:    data/<MÃ>/cafef_bctc.json

Mỗi số giữ đúng giá trị gốc (đồng), kèm mã chỉ tiêu, tên, kỳ và nguồn.
Không làm tròn, không nội suy, không tính lại. Kiểm tra cân đối để cảnh
báo, không sửa số.
"""
import json
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

API = "https://apiweb.cafef.vn/api/v1/BCTC/GetReportSummary?symbol={sym}&pageIndex={page}"
HEADERS = {"User-Agent": "Mozilla/5.0", "Accept": "application/json",
           "Referer": "https://cafef.vn/"}
SOURCE = "CafeF (apiweb.cafef.vn), BCTC tóm tắt theo quý"


def get(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"không tải được {url}: {last}")


def fetch(sym):
    sym = sym.upper()
    pages, template, per_block = 0, {}, {}
    page = 1
    while True:
        j = get(API.format(sym=sym, page=page))
        if not j.get("isSuccess"):
            raise RuntimeError(f"CafeF báo lỗi: {j}")
        v = j["value"]
        for t in v["templace"]:
            for r in t["data"]:
                template[r["code"]] = {"name": r["name"], "level": r["lever"], "block": t["code"]}
        got = 0
        for blk in v["data"]:
            for p in blk["data"]:
                key = (blk["code"], p["time"])
                if key in per_block:
                    continue
                per_block[key] = {d["code"]: d["value"] for d in p["data"]}
                got += 1
        pages += 1
        if got == 0 or pages >= 20:
            break
        page += 1
    periods = {}
    for (blk, time_), vals in per_block.items():
        periods.setdefault(time_, {})[blk] = vals
    return sym, template, periods, pages


def checks(periods):
    """Cảnh báo, không sửa số."""
    warn = []
    for t, b in periods.items():
        c = b.get("CDKT")
        if not c:
            continue
        a, ca, na = c.get("CDKT_27"), c.get("CDKT_17"), c.get("CDKT_23")
        l, e = c.get("CDKT_28"), c.get("CDKT_31")
        if None not in (a, ca, na) and abs(ca + na - a) > 1e6:
            warn.append(f"{t}: tài sản ngắn hạn + dài hạn lệch tổng tài sản {ca + na - a:,.0f}")
        if None not in (a, l, e) and abs(l + e - a) > 1e6:
            warn.append(f"{t}: nợ phải trả + vốn chủ lệch tổng tài sản {l + e - a:,.0f}")
    return warn


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sym, template, periods, pages = fetch(sys.argv[1])
    out = Path("data") / sym
    out.mkdir(parents=True, exist_ok=True)
    doc = {"symbol": sym, "source": SOURCE, "fetched": date.today().isoformat(),
           "unit": "đồng (giá trị gốc từ nguồn)", "indicators": template,
           "periods": dict(sorted(periods.items(), key=lambda kv: (kv[0][-4:], kv[0][:2]), reverse=True))}
    w = checks(periods)
    doc["warnings"] = w
    (out / "cafef_bctc.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{sym}: {len(periods)} kỳ, {len(template)} chỉ tiêu, {pages} trang -> {out/'cafef_bctc.json'}")
    for x in w:
        print("CẢNH BÁO:", x)
    if not w:
        print("Kiểm tra cân đối: khớp ở mọi kỳ.")


if __name__ == "__main__":
    main()
