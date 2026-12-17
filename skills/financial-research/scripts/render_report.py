"""Report Factory: render an audited ResearchModel to PDF (ReportLab).

Every number printed in a table is read from the ledger by claim name, so tables cannot
drift from the model. Fonts are configurable (Vietnamese glyphs required)."""
from __future__ import annotations
import os
from decimal import Decimal
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (CondPageBreak, SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether)
from reportlab.graphics.shapes import Drawing, String
from reportlab.graphics.charts.lineplots import LinePlot
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.widgets.markers import makeMarker
from .research import ResearchModel
from .validate import check_ledger_complete

FONT_CANDIDATES = {
    "regular": ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf",
                "/Library/Fonts/Arial Unicode.ttf"],
    "bold": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
             "/Library/Fonts/Arial Bold.ttf"],
}
NAVY = colors.HexColor("#1F3A5F")
GREY = colors.HexColor("#F2F4F7")


def register_fonts(regular=None, bold=None):
    def pick(kind, given):
        for p in ([given] if given else []) + [os.environ.get(f"FR_FONT_{kind.upper()}")] + FONT_CANDIDATES[kind]:
            if p and Path(p).exists():
                return p
        raise FileNotFoundError(f"no {kind} font with Vietnamese glyphs; pass --font-{kind}")
    pdfmetrics.registerFont(TTFont("FR", pick("regular", regular)))
    pdfmetrics.registerFont(TTFont("FR-B", pick("bold", bold)))


class Raw(str):
    """Text to print verbatim even if it equals a claim name."""


INT_UNITS = {"cp", "phiên"}
KIND_VI = {"actual": "thực tế", "forecast": "dự phóng", "assumption": "giả định", "derived": "tính toán",
           "broker_estimate": "ước tính CTCK"}
NA = "không khả dụng"


def fmt(v, unit=""):
    """Vietnamese number format: 1.234,5"""
    if v is None:
        return "n/a"
    v = Decimal(v)
    if unit in INT_UNITS or (unit.startswith("VND") and abs(v) >= 100):
        s = f"{v:,.0f}"
    elif unit in ("x",):
        s = f"{v:,.2f}"
    elif unit == "%":
        s = f"{v:,.1f}" if abs(v) >= 1 or v == 0 else f"{v:,.3f}"
    else:
        s = f"{v:,.2f}" if abs(v) < 1000 else f"{v:,.1f}"
    return s.replace(",", "§").replace(".", ",").replace("§", ".")


def _styles():
    base = dict(fontName="FR", fontSize=9.2, leading=12.5)
    return {
        "h1": ParagraphStyle("h1", fontName="FR-B", fontSize=17, leading=22, textColor=NAVY, spaceAfter=6),
        "h2": ParagraphStyle("h2", fontName="FR-B", fontSize=12, leading=16, textColor=NAVY, spaceBefore=10, spaceAfter=4,
                             keepWithNext=1),
        "p": ParagraphStyle("p", **base, spaceAfter=4),
        "h3": ParagraphStyle("h3", fontName="FR-B", fontSize=10, leading=13, textColor=NAVY, spaceBefore=6,
                             spaceAfter=2, keepWithNext=1),
        "small": ParagraphStyle("s", fontName="FR", fontSize=7.4, leading=9.5, textColor=colors.HexColor("#555555")),
        "cell": ParagraphStyle("c", fontName="FR", fontSize=8, leading=10),
        "cellb": ParagraphStyle("cb", fontName="FR-B", fontSize=8, leading=10, textColor=colors.white),
    }


class Builder:
    def __init__(self, model: ResearchModel):
        self.m = model
        self.st = _styles()
        self.story = []
        self.shown = []   # (claim, displayed text) for validation
        self.missing = []

    def P(self, text, style="p"):
        if style in ("h2", "h3"):   # never leave a heading alone at the bottom of a page
            self.story.append(CondPageBreak((45 if style == "h2" else 30) * mm))
        self.story.append(Paragraph(text, self.st[style]))

    def val(self, name):
        c = self.m.ledger.claims.get(name)
        if c is None:
            self.missing.append(name)
            return NA
        txt = fmt(c.value, c.unit)
        self.shown.append((name, txt))      # displayed TEXT, validated against the ledger after formatting
        return txt

    def table(self, header, rows, widths=None, note=None):
        data = [[Paragraph(h, self.st["cellb"]) for h in header]]
        for r in rows:
            data.append([Paragraph(self.val(x) if isinstance(x, str) and not isinstance(x, Raw) and x in self.m.ledger.claims else str(x), self.st["cell"])
                         for x in r])
        t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, GREY]),
            ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#C8CED6")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ]))
        block = [t]
        if len(data) <= 1:
            return
        if note:
            block.append(Paragraph(note, self.st["small"]))
        # short tables stay in one piece; long ones split across pages with the header row repeated
        self.story.extend(block) if len(data) > 25 else self.story.append(KeepTogether(block))
        self.story.append(Spacer(1, 4))

    def kv(self, pairs, note=None):
        rows = []
        for lab, name in pairs:
            c = None if isinstance(name, Raw) else self.m.ledger.claims.get(name)
            if c is None and not isinstance(name, Raw):
                self.missing.append(name)
                rows.append([lab, Raw(NA), "", "", ""])
            elif isinstance(name, Raw):
                rows.append([lab, name, "", "", ""])
            else:
                rows.append([lab, name, c.unit, c.period, KIND_VI.get(c.kind, c.kind)])
        self.table(["Chỉ tiêu", "Giá trị", "Đơn vị", "Kỳ", "Loại"], rows,
                   widths=[60 * mm, 28 * mm, 28 * mm, 34 * mm, 26 * mm], note=note)

    def price_chart(self):
        pts = self.m.series.get("price")
        if not pts or len(pts) < 2:
            return
        d = Drawing(170 * mm, 55 * mm)
        lp = LinePlot()
        lp.x, lp.y, lp.width, lp.height = 14 * mm, 10 * mm, 150 * mm, 38 * mm
        lp.data = [[(i, v) for i, (_, v) in enumerate(pts)]]
        lp.lines[0].strokeColor = NAVY
        lp.lines[0].symbol = makeMarker("FilledCircle", size=2)
        lp.xValueAxis.valueSteps = list(range(0, len(pts), max(1, len(pts) // 5)))
        lp.xValueAxis.labelTextFormat = lambda i: pts[int(i)][0][5:] if int(i) < len(pts) else ""
        for ax in (lp.xValueAxis, lp.yValueAxis):
            ax.labels.fontName, ax.labels.fontSize = "FR", 7
        lp.yValueAxis.labelTextFormat = lambda v: fmt(v, "cp")
        d.add(lp)
        d.add(String(14 * mm, 51 * mm, "Giá đóng cửa (VND), phiên đã hoàn tất — nguồn: get_stock_price",
                     fontName="FR", fontSize=7.5))
        self.story.append(d)

    def quarterly_chart(self):
        q = self.m.series.get("quarterly")
        if not q or len(q) < 2:
            return
        d = Drawing(170 * mm, 60 * mm)
        bc = VerticalBarChart()
        bc.x, bc.y, bc.width, bc.height = 14 * mm, 12 * mm, 150 * mm, 40 * mm
        bc.data = [[float(r[1] or 0) for r in q], [float(r[2] or 0) for r in q]]
        bc.categoryAxis.categoryNames = [r[0] for r in q]
        bc.bars[0].fillColor, bc.bars[1].fillColor = NAVY, colors.HexColor("#E0A030")
        for ax in (bc.categoryAxis, bc.valueAxis):
            ax.labels.fontName, ax.labels.fontSize = "FR", 7
        bc.valueAxis.valueMin = 0
        d.add(bc)
        d.add(String(14 * mm, 56 * mm, "Doanh thu thuần (xanh) và LNST (cam), tỷ VND — nguồn: get_fundamentals Q",
                     fontName="FR", fontSize=7.5))
        self.story.append(d)


def _footer(canvas, doc, text):
    canvas.saveState()
    canvas.setFont("FR", 7)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(15 * mm, 10 * mm, text)
    canvas.drawRightString(195 * mm, 10 * mm, f"Trang {doc.page}")
    canvas.restoreState()


def render(model: ResearchModel, out_path, font_regular=None, font_bold=None) -> dict:
    register_fonts(font_regular, font_bold)
    check_ledger_complete(model.ledger)
    m, inp = model, model.inputs
    b = Builder(model)
    tk = inp["ticker"]
    L = m.ledger.claims

    # 1. Cover / executive summary
    if m.synthetic:
        b.P("DỮ LIỆU TỔNG HỢP (SYNTHETIC) — CHỈ DÙNG KIỂM THỬ, KHÔNG PHẢI DỮ LIỆU THỊ TRƯỜNG", "h2")
    b.P(f"{inp.get('company_name', tk)} ({tk} – {inp.get('exchange', '')})", "h1")
    b.P(f"Báo cáo phân tích cơ bản · Ngày nghiên cứu {inp['research_date']} · Phiên tham chiếu "
        f"{inp['reference_session']} · Tiền tệ {inp.get('currency', 'VND')} · Kỳ hạn {inp.get('horizon', 'n/a')}", "small")
    b.P("1. Tóm tắt", "h2")
    summ = [("Giá tham chiếu", "price.ref"), ("Số phiên đã hoàn tất trong dữ liệu", "price.sessions")]
    summ += [(f"Giá trị P/E – {r[0]} (tương đương trước quyền)", r[5]) for r in m.tables.get("pe", {}).get("rows", [])]
    summ += [(f"Chênh lệch – {r[0]}", r[6]) for r in m.tables.get("pe", {}).get("rows", [])]
    b.kv(summ, note="Các trường hợp định giá là giả định độc lập, không phải xác suất hay khuyến nghị đầu tư; "
                    "không phải lợi nhuận đảm bảo.")
    if inp.get("thesis"):
        b.P("Luận điểm của chuyên viên (đầu vào, không phải dữ liệu MCP): " + inp["thesis"])
    if inp.get("risks"):
        b.P("<b>Rủi ro chính:</b> " + " ".join(inp["risks"][:2]))
    if m.blocked:
        b.P("<b>Hạn chế quan trọng:</b> chưa thực hiện " + ", ".join(dict.fromkeys(n for n, _ in m.blocked))
            + " do thiếu đầu vào (chi tiết mục 13).")

    # 2. Data & method
    b.P("2. Dữ liệu và phương pháp", "h2")
    b.P("MCP là tầng dữ liệu; số liệu BCTC sơ cấp do chuyên viên cung cấp kèm nguồn; mọi phép tính được "
        "thực hiện bằng engine Python tất định (Decimal) và lưu trong sổ kiểm toán (Phụ lục). "
        "Giá trị null từ MCP được giữ nguyên và liệt kê ở mục hạn chế.")
    for w in dict.fromkeys(m.warnings):
        b.P("⚠ " + w, "small")

    # 3. Business & industry (analyst inputs only)
    if inp.get("business"):
        b.P("3. Doanh nghiệp và ngành", "h2")
        for para in inp["business"]:
            b.P(para)

    # 4. Results
    if "quarterly" in m.tables:
        b.P("4. Kết quả kinh doanh và chất lượng lợi nhuận", "h2")
        b.quarterly_chart()
        t = m.tables["quarterly"]
        b.table(t["header"], t["rows"], note="Nguồn: get_fundamentals (Q). EPS/ROE theo định nghĩa nguồn, chưa chuẩn hóa.")
        ytd = [("Doanh thu lũy kế năm", "ytd.rev"), ("Tăng trưởng DT cùng kỳ", "ytd.rev_yoy"),
               ("LNST lũy kế năm", "ytd.ni"), ("Tăng trưởng LNST cùng kỳ", "ytd.ni_yoy"),
               ("LNST 4 quý gần nhất", "ttm.ni")]
        if any(k.startswith("disc.") for k in L):
            ytd += [("Chênh lệch DT lũy kế MCP vs BCTC", "recon.ytd.rev"),
                    ("Chênh lệch LNST lũy kế MCP vs BCTC", "recon.ytd.ni")]
        b.kv(ytd, note="Kỳ của từng dòng ở cột Kỳ. Đối chiếu MCP với BCTC công bố; ngưỡng chấp nhận 0,2%.")

    # 5. Balance sheet & cash flow
    disc = [(c.formula, n) for n, c in L.items() if n.startswith("disc.")]
    if disc:
        b.P("5. Bảng cân đối và dòng tiền", "h2")
        nc = [("Tiền ròng (proxy thanh khoản)", "calc.net_cash")] if "calc.net_cash" in L else \
             [("Tiền + ĐTNH − nợ vay ngắn hạn (chưa trừ nợ dài hạn)", "calc.net_cash_st")]
        b.kv(disc + [("Biên LN gộp lũy kế", "calc.gm_ytd"), ("FCF đơn giản (CFO − capex)", "calc.fcf")] + nc,
             note="Nguồn: BCTC hợp nhất do chuyên viên cung cấp (xem Phụ lục). FCF đơn giản chưa trừ lãi vay/cổ tức; "
                  "tiền ròng là proxy, không phải toàn bộ là tiền tự do.")

    # 6. Corporate actions
    acts = inp.get("_pending_actions") or []
    if acts:
        b.P("6. Sự kiện doanh nghiệp", "h2")
        for i, a in enumerate(acts):
            b.P(f"Ngày đăng ký cuối cùng {a.record_date}; ngày GDKHQ {a.ex_date or 'chưa công bố'}; "
                f"ngày thanh toán tiền {a.payment_date or 'n/a'}. Nguồn: {a.source}.")
            b.kv([("Tỷ lệ thưởng cổ phiếu", f"ca.{i}.bonus"), ("Cổ tức tiền", f"ca.{i}.cash"),
                  ("Giá lý thuyết sau quyền (minh họa)", f"ca.{i}.terp"),
                  ("Cổ phiếu trước sự kiện", "shares.pre"), ("Cổ phiếu sau sự kiện (tối đa)", "shares.post")],
                 note="Cổ phiếu thưởng không phải lợi nhuận đầu tư. Giá trị cho 1 cổ phiếu trước quyền = "
                      "giá trị sau quyền × (1 + tỷ lệ thưởng) + cổ tức tiền.")

    # 7. Forecast
    if "forecast" in m.tables:
        b.P("7. Dự phóng", "h2")
        t = m.tables["forecast"]
        b.table(t["header"], t["rows"], note=f"Nguồn: {inp['forecast']['source']}. " + inp["forecast"].get("note", ""))

    # 8. Valuation
    t = m.tables.get("pe")
    mode = t["mode"] if t else None
    titles = {"multiple_sensitivity": "8. Độ nhạy theo hệ số P/E",
              "earnings_scenario": "8. Định giá theo kịch bản lợi nhuận",
              "mixed": "8. Định giá theo kịch bản (kết hợp kịch bản lợi nhuận và độ nhạy P/E)"}
    b.P(titles.get(mode, "8. Định giá"), "h2")
    if t:
        if mode == "multiple_sensitivity":
            b.P(f"Các mức P/E dưới đây dùng cùng một LNST chuẩn hóa {b.val(t['rows'][0][2])} tỷ đồng; đây là độ nhạy "
                "theo bội số, không phải kịch bản lợi nhuận thận trọng hay tích cực.")
        elif mode == "mixed":
            b.P("Bảng kết hợp hai loại dòng: dòng có cơ sở “LNST riêng của kịch bản” là kịch bản lợi nhuận; dòng có cơ sở "
                "“LNST cơ sở” chỉ thay đổi hệ số P/E trên cùng LNST dự phóng cơ sở. Không so sánh trực tiếp hai loại "
                "như các kịch bản cùng bản chất.")
        b.table(t["header"], t["rows"], note=inp["valuation"]["pe"].get("note", ""))
    for key, lab in (("ev_ebitda", "EV/EBITDA"), ("dcf", "DCF FCFF")):
        k = f"val.{key}"
        if f"{k}.post" not in L:
            continue
        cfg = inp["valuation"][key]
        b.P(f"Kiểm tra chéo – {lab}: cầu nối từ giá trị doanh nghiệp sang giá trị cổ phiếu", "p")
        rows = [("Ngày định giá", Raw(str(cfg["valuation_date"])))]
        if key == "ev_ebitda":
            rows += [("EBITDA", f"{k}.ebitda"), ("Bội số EV/EBITDA", f"{k}.mult")]
        else:
            rows += [("WACC", f"{k}.wacc"), ("Tăng trưởng dài hạn g", f"{k}.g")]
            if f"{k}.roic" in L:
                rows.append(("ROIC dài hạn", f"{k}.roic"))
            rows += [("PV dòng tiền giai đoạn dự phóng", f"{k}.pv_explicit"), ("PV giá trị cuối kỳ", f"{k}.pv_terminal"),
                     ("Tỷ trọng giá trị cuối kỳ", f"{k}.tv_share")]
        rows += [("Giá trị doanh nghiệp (EV)", f"{k}.ev"), ("Trừ: nợ ròng", f"{k}.net_debt"),
                 ("Trừ: lợi ích cổ đông không kiểm soát", f"{k}.minorities"),
                 ("Giá trị vốn chủ thuộc cổ đông công ty mẹ", f"{k}.equity"),
                 ("Số cổ phiếu (mẫu số)", f"{k}.shares"),
                 ("Giá trị/cp sau sự kiện", f"{k}.post"), ("Tương đương trước quyền", f"{k}.incl"),
                 ("Chênh lệch so với giá", f"{k}.upside")]
        b.kv(rows)

    # 9. Sensitivity
    sens = [(c.formula, n) for n, c in L.items() if n.startswith("sens.")]
    if sens:
        b.P("9. Phân tích độ nhạy", "h2")
        b.kv(sens, note="Sản lượng cố định, trước chuyển giá và bù trừ chi phí.")

    # 10. Relative valuation
    b.P("10. Định giá tương đối", "h2")
    b.price_chart()
    t = m.tables.get("relative")
    if t and t["rows"]:
        b.table(t["header"], t["rows"], note="P/E, P/B theo định nghĩa nguồn (get_valuation_history / get_index_valuation).")
    if "probe.eps_implied" in L:
        last_q = m.tables["quarterly"]["rows"][-1][5] if "quarterly" in m.tables else None
        b.kv([("EPS ngụ ý = giá / P/E nguồn", "probe.eps_implied")] + ([("EPS nguồn quý gần nhất", last_q)] if last_q else []),
             note="Kiểm tra định nghĩa EPS: nếu hai giá trị khớp, P/E nguồn dùng EPS này.")

    # 11. Broker evidence
    b.P("11. Bằng chứng từ công ty chứng khoán", "h2")
    brokers = inp.get("broker_evidence") or []
    if brokers:
        b.table(["Nguồn", "Ngày báo cáo", "Giá tham chiếu", "Khuyến nghị/ghi chú"],
                [[x["source"], x["report_date"], x.get("price_basis", "n/a"), x.get("note", "")] for x in brokers],
                note="Không lấy trung bình giá mục tiêu khác ngày, giá cơ sở và kỳ hạn.")
    else:
        b.P("Chưa có báo cáo CTCK nào được trích xuất có kiểm chứng vào bộ đầu vào; mục này để trống thay vì suy đoán.")

    # 12. Risks & catalysts
    if inp.get("risks") or inp.get("catalysts"):
        b.P("12. Rủi ro, động lực và điểm theo dõi", "h2")
        for r in inp.get("risks", []):
            b.P("• Rủi ro: " + r)
        for c in inp.get("catalysts", []):
            b.P("• Động lực/theo dõi: " + c)

    # 13. Limitations
    b.story.append(PageBreak())
    b.P("13. Hạn chế", "h2")
    b.P("13.1. Phân tích chưa thể thực hiện", "h3")
    for name, why in dict.fromkeys(m.blocked) or [("—", "không có")]:
        b.P(f"• {name}: {why}")
    b.P("13.2. Dữ liệu còn thiếu", "h3")
    gaps = list(dict.fromkeys(m.gaps)) + [("Báo cáo", f"chỉ tiêu không khả dụng: {n}") for n in dict.fromkeys(b.missing)]
    for topic, g in gaps or [("—", "không có")]:
        b.P(f"• {topic}: {g}")
    b.P("Phụ lục A. Nguồn", "h2")
    for s in dict.fromkeys(m.sources):
        b.P(s, "small")
    if m.source_errors:
        b.P("Phụ lục C. Lỗi nguồn dữ liệu (mã gốc)", "h2")
        import json as _json
        for e in m.source_errors:
            raw = {k: e.get(k) for k in ("tool", "symbol", "arguments", "error", "error_codes", "error_sources",
                                         "error_type", "source", "warning") if e.get(k) not in (None, "", [], {})}
            b.P(_json.dumps(raw, ensure_ascii=False), "small")
    b.P("Phụ lục B. Sổ kiểm toán số liệu", "h2")
    b.table(["Mã claim", "Giá trị", "Đơn vị", "Kỳ", "Loại", "Công thức"],
            [[Raw(n), n, c.unit, c.period, KIND_VI.get(c.kind, c.kind), c.formula] for n, c in L.items()],
            widths=[40 * mm, 22 * mm, 22 * mm, 26 * mm, 22 * mm, 48 * mm])
    b.P("Tuyên bố miễn trừ: Tài liệu chỉ phục vụ nghiên cứu, không phải lời khuyên đầu tư. Các kịch bản không "
        "hàm ý xác suất. Dữ liệu LATEST_SNAPSHOT không dùng cho kiểm định lịch sử theo thời điểm.", "small")

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(out_path), pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=15 * mm, bottomMargin=18 * mm, title=f"{tk} – báo cáo phân tích",
                            author="financial-research skill")
    foot = f"{tk} · {inp['research_date']} · financial-research · không phải khuyến nghị đầu tư" + (" · SYNTHETIC" if m.synthetic else "")
    doc.build(b.story, onFirstPage=lambda c, d: _footer(c, d, foot), onLaterPages=lambda c, d: _footer(c, d, foot))
    from .validate import check_displayed_against_ledger
    check_displayed_against_ledger(b.shown, m.ledger)
    return {"path": str(out_path), "shown": b.shown, "missing": b.missing}
