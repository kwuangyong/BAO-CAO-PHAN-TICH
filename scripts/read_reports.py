#!/usr/bin/env python3
"""Đọc các PDF phân tích/báo cáo trong input/<MÃ>/ và lưu text + bảng theo trang.

Dùng:  python3 scripts/read_reports.py ACV
Vào:   input/<MÃ>/*.pdf
Ra:    data/<MÃ>/reports.json

Chỉ trích xuất, không diễn giải. Mỗi mẩu chữ/số đi kèm tên file và số trang
để truy nguồn. "candidates" là các dòng chứa từ khóa (khuyến nghị, giá mục
tiêu, dự phóng, EPS...) để người rà soát, không phải số đã được duyệt.
"""
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

import pdfplumber

KEYWORDS = {
    "recommendation": r"khuyến nghị|recommendation|\b(MUA|BÁN|NẮM GIỮ|KHẢ QUAN|TRUNG LẬP|BUY|SELL|HOLD|OUTPERFORM)\b",
    "target_price": r"giá mục tiêu|target price|\bTP\b",
    "forecast": r"dự phóng|dự báo|forecast|\b20(2[5-9]|3[0-5])[FE]\b",
    "earnings": r"doanh thu|LNST|lợi nhuận|EPS|\bP/E\b|\bP/B\b|\bROE\b|\bEBITDA\b",
    "risk": r"rủi ro|risk",
}
DATE_RE = re.compile(r"\b(\d{1,2})[/.-](\d{1,2})[/.-](20\d{2})\b")


def read_pdf(path):
    pages, scanned = [], 0
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages, 1):
            text = page.extract_text() or ""
            if len(text.strip()) < 30:
                scanned += 1
            tables = []
            try:
                for t in page.extract_tables():
                    rows = [[(c or "").strip() for c in row] for row in t if any(row)]
                    if len(rows) >= 2:
                        tables.append(rows)
            except Exception:  # noqa: BLE001
                pass
            pages.append({"page": i, "text": text, "tables": tables})
    return pages, scanned


def candidates(pages):
    out = {k: [] for k in KEYWORDS}
    for p in pages:
        for line in p["text"].splitlines():
            for k, rx in KEYWORDS.items():
                if re.search(rx, line, re.I) and len(out[k]) < 60:
                    out[k].append({"page": p["page"], "line": line.strip()})
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sym = sys.argv[1].upper()
    src = Path("input") / sym
    pdfs = sorted(src.glob("*.pdf")) + sorted(src.glob("*.PDF"))
    if not pdfs:
        sys.exit(f"Không có PDF nào trong {src}/")
    docs = []
    for f in pdfs:
        pages, scanned = read_pdf(f)
        first = pages[0]["text"] if pages else ""
        dates = [f"{d}/{m}/{y}" for d, m, y in DATE_RE.findall(first)][:3]
        doc = {
            "file": f.name,
            "sha256": hashlib.sha256(f.read_bytes()).hexdigest()[:16],
            "n_pages": len(pages),
            "dates_on_first_page": dates,
            "first_lines": [l.strip() for l in first.splitlines() if l.strip()][:8],
            "candidates": candidates(pages),
            "pages": pages,
        }
        if scanned:
            doc["warning"] = (f"{scanned}/{len(pages)} trang gần như không có lớp chữ "
                              "(có thể là ảnh quét, cần OCR); số trên các trang này chưa được đọc")
        docs.append(doc)
        print(f"{f.name}: {len(pages)} trang, ngày đầu trang {dates or 'không thấy'}"
              + (f"  CẢNH BÁO: {doc['warning']}" if scanned else ""))
    out = Path("data") / sym
    out.mkdir(parents=True, exist_ok=True)
    (out / "reports.json").write_text(
        json.dumps({"symbol": sym, "read": date.today().isoformat(), "reports": docs},
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"-> {out/'reports.json'}")


if __name__ == "__main__":
    main()
