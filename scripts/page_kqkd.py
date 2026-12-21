#!/usr/bin/env python3
"""Dựng trang "Kết quả kinh doanh theo quý" từ data/<MÃ>/cafef_bctc.json.

Dùng:  python3 scripts/page_kqkd.py ACV
Ra:    output/<MÃ>/trang_kqkd.png   (3840x2160)

Bố cục theo skill: nhận định có con số ở trên, hai đồ thị khác mặt nhau ở
dưới (quy mô + biên gộp / lợi nhuận ròng). Mọi con số tính từ JSON; câu chữ
chỉ nêu điều số liệu cho thấy, không suy nguyên nhân.
Font: DejaVu (có đủ dấu tiếng Việt) thay cho Source Serif/IBM Plex vì repo
chưa có thư mục fonts/. Palette dưới đây là palette ngành hạ tầng hàng không.
"""
import json
import sys
from pathlib import Path
from PIL import ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills/equity-research-infographic/templates"))
import report_common as rc  # noqa: E402

DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans{}.ttf"
rc.F = lambda s, w=400: ImageFont.truetype(DJ.format("-Bold" if w >= 600 else ""), s)
rc.FS = lambda s, w=700: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", s)
F, FS, num = rc.F, rc.FS, rc.num

# Palette hạ tầng hàng không: navy, xanh trời, hổ phách (dự phóng, chưa dùng ở trang này)
NAVY, SKY = (20, 52, 88), (96, 150, 196)
rc.FORECAST_D = NAVY  # màu cụm nhấn tiêu đề; hổ phách dành cho dự phóng
RISK, RISK_L = rc.RISK, rc.RISK_L
INK, MUTED, LINE = rc.INK, rc.MUTED, rc.LINE
H = 2160


def pct(a, b):
    return (a / b - 1) * 100


def sgn(v, dec=1):
    return ("+" if v > 0 else "-" if v < 0 else "") + num(abs(v), dec) + "%"


def quarters(n=8):
    out, y, q = [], 2026, 3
    while len(out) < n:
        out.append(f"Q{q}-{y}")
        q -= 1
        if q == 0:
            q, y = 4, y - 1
    return out[::-1]


def main():
    sym = sys.argv[1].upper()
    d = json.loads(Path(f"data/{sym}/cafef_bctc.json").read_text(encoding="utf-8"))
    P = d["periods"]
    val = lambda t, c: P[t]["KQKD"][c] / 1e9  # tỷ đồng
    qs = quarters()
    last = qs[-1]
    prev = last[:3] + str(int(last[3:]) - 1)  # cùng kỳ năm trước
    rev, gp, np_ = (lambda t: val(t, "KQKD_2")), (lambda t: val(t, "KQKD_4")), (lambda t: val(t, "KQKD_14"))
    d_rev, d_gp, d_np = pct(rev(last), rev(prev)), pct(gp(last), gp(prev)), pct(np_(last), np_(prev))
    gm_now, gm_prev = gp(last) / rev(last) * 100, gp(prev) / rev(prev) * 100
    nm = lambda y: sum(np_(f"Q{i}-{y}") for i in (1, 2, 3))
    d_9m = pct(nm(2026), nm(2025))
    pa = lambda dv: "giảm" if dv < 0 else "tăng"

    rc.H = H  # trang độc lập 16:9
    pg = rc.Page(rc.WHITE)
    d_ = pg.d
    M = rc.M

    y = pg.headline(f"LNST quý 3/2026 {pa(d_np)} {num(abs(d_np), 0)}% cùng kỳ, ",
                    f"doanh thu chỉ {pa(d_rev)} {num(abs(d_rev), 0)}%",
                    f"{sym} · kết quả kinh doanh hợp nhất theo quý · tỷ đồng", size=92)

    # --- phân tích ở trên ---
    txt = (f"Doanh thu thuần quý 3/2026 đạt {num(rev(last), 0)} tỷ ({sgn(d_rev)} so với cùng kỳ). "
           f"Lợi nhuận gộp còn {num(gp(last), 0)} tỷ ({sgn(d_gp)}), nên biên gộp rơi từ {num(gm_prev)}% xuống "
           f"{num(gm_now)}%, tức {num(gm_prev - gm_now)} điểm phần trăm. "
           f"LNST cổ đông công ty mẹ là {num(np_(last), 0)} tỷ ({sgn(d_np)}). "
           f"Lũy kế 9 tháng 2026, LNST cổ đông mẹ {num(nm(2026), 0)} tỷ, {pa(d_9m)} {num(abs(d_9m))}% so với 9 tháng 2025: "
           f"mức giảm tập trung ở quý 3.")
    y = pg.para(M, y + 30, txt, F(40), 2480, INK, lh=60)
    pg.para(M, y + 14, "Số liệu nguồn không nêu nguyên nhân sụt biên gộp; cần đối chiếu thuyết minh BCTC quý 3 trước khi kết luận.",
            F(31), 2480, MUTED, lh=46)
    # ba số neo bên phải
    kx = 2700
    for i, (v, lab) in enumerate([(sgn(d_rev, 1), "Doanh thu thuần, so cùng kỳ"),
                                   (sgn(d_gp, 1), "Lợi nhuận gộp, so cùng kỳ"),
                                   (sgn(d_np, 1), "LNST cổ đông mẹ, so cùng kỳ")]):
        yy = 215 + i * 155
        d_.text((kx, yy), v, font=FS(76), fill=RISK if i else NAVY)
        d_.text((kx + 400, yy + 40), lab, font=F(29), fill=MUTED)

    top = 700
    d_.line((M, top - 20, rc.W - M, top - 20), fill=LINE, width=3)

    def frame(x0, x1, title, sub):
        d_.text((x0, top), title, font=FS(46), fill=INK)
        d_.text((x0, top + 66), sub, font=F(29), fill=MUTED)

    def nice(m):
        for step in (500, 1000, 2000, 2500, 5000):
            top_ = ((m * 1.08) // step + 1) * step
            if top_ / step <= 8:
                return top_, step
        return m * 1.1, 1000

    def axes(x0, x1, y0, y1, amax, step):
        v = 0
        while v <= amax:
            yy = y1 - int((y1 - y0) * v / amax)
            d_.line((x0, yy, x1, yy), fill=LINE if v else INK, width=2 if v else 3)
            d_.text((x0, yy - 34), num(v, 0), font=F(25), fill=MUTED)
            v += step

    # --- đồ thị 1: quy mô và biên gộp ---
    x0, x1 = M, 1880
    frame(x0, x1, "Doanh thu và lợi nhuận gộp: biên gộp quý 3/2026 thấp nhất 8 quý",
          "Tỷ đồng, 8 quý gần nhất · dòng dưới là biên gộp = lợi nhuận gộp / doanh thu thuần")
    y0, y1 = top + 170, top + 1170
    amax, step = nice(max(rev(q) for q in qs))
    axes(x0, x1, y0, y1, amax, step)
    gw = (x1 - x0 - 90) / len(qs)
    for i, q in enumerate(qs):
        gx = x0 + 90 + int(i * gw)
        for j, (v, col) in enumerate([(rev(q), NAVY), (gp(q), SKY)]):
            bw = int(gw * 0.36)
            bx = gx + 10 + j * (bw + 6)
            h = rc.scale(v, amax, y1 - y0)
            d_.rectangle((bx, y1 - h, bx + bw, y1), fill=col)
            d_.text((bx + bw // 2, y1 - h - 34), num(v, 0), font=F(25), fill=INK, anchor="mt")
        d_.text((gx + int(gw * 0.4), y1 + 14), q.replace("-", "/"), font=F(27), fill=INK, anchor="mt")
        gm = gp(q) / rev(q) * 100
        d_.text((gx + int(gw * 0.4), y1 + 60), num(gm, 1) + "%", font=F(29, 700),
                fill=RISK if q == last else MUTED, anchor="mt")
    d_.rectangle((x0 + 90, y1 + 118, x0 + 118, y1 + 140), fill=NAVY)
    d_.text((x0 + 130, y1 + 112), "Doanh thu thuần", font=F(27), fill=INK)
    d_.rectangle((x0 + 420, y1 + 118, x0 + 448, y1 + 140), fill=SKY)
    d_.text((x0 + 460, y1 + 112), "Lợi nhuận gộp", font=F(27), fill=INK)

    # --- đồ thị 2: lợi nhuận ròng ---
    x0, x1 = 1960, rc.W - M
    frame(x0, x1, "LNST cổ đông mẹ: quý 3 thấp nhất trong 8 quý",
          "Tỷ đồng, 8 quý gần nhất · cột đỏ là quý 3/2026")
    amax2, step2 = nice(max(np_(q) for q in qs))
    axes(x0, x1, y0, y1, amax2, step2)
    gw = (x1 - x0 - 90) / len(qs)
    for i, q in enumerate(qs):
        gx = x0 + 90 + int(i * gw)
        bw = int(gw * 0.56)
        h = rc.scale(np_(q), amax2, y1 - y0)
        d_.rectangle((gx + 12, y1 - h, gx + 12 + bw, y1), fill=RISK if q == last else NAVY)
        d_.text((gx + 12 + bw // 2, y1 - h - 34), num(np_(q), 0), font=F(25), fill=INK, anchor="mt")
        d_.text((gx + 12 + bw // 2, y1 + 14), q.replace("-", "/"), font=F(27), fill=INK, anchor="mt")
    ref = qs[-5]
    d_.text((x0 + 90, y1 + 70), f"Cùng kỳ {prev.replace('-', '/')}: {num(np_(prev), 0)} tỷ · "
            f"quý 3/2026: {num(np_(last), 0)} tỷ ({sgn(d_np)})", font=F(29), fill=MUTED)

    pg.source(f"Nguồn: CafeF (apiweb.cafef.vn), báo cáo tài chính tóm tắt theo quý, lấy ngày {d['fetched']}. "
              "Chưa đối chiếu với BCTC gốc của doanh nghiệp. Biên gộp tính từ hai dòng trên cùng nguồn.")
    out = Path("output") / sym
    out.mkdir(parents=True, exist_ok=True)
    f = out / "trang_kqkd.png"
    pg.save(str(f))
    print("->", f)


if __name__ == "__main__":
    main()
