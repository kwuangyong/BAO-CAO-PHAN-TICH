"""Design system dùng chung cho trang báo cáo phân tích infographic.

KHÔNG có palette chuẩn. Khối PALETTE dưới đây chỉ là một ví dụ ứng dụng
(công nghiệp vật liệu); mỗi báo cáo suy ra palette riêng theo ngành, vĩ
mô và thương hiệu, rồi sửa ngay tại đây. Thứ cố định là VAI TRÒ của từng
màu và các hàm vẽ. File này không chứa số liệu doanh nghiệp nào.

Canvas: 3840x1976 cho vùng nội dung dưới slide master (master đã có
logo/header/footer/số trang, đừng vẽ thêm). Trang độc lập 16:9 thì đặt
H = 2160 trước khi tạo Page.

Font: đặt SourceSerif4-Bold.ttf và IBMPlexSans.ttf trong ../fonts/ hoặc
sửa SERIF/SANS. Kiểm tra đủ dấu tiếng Việt; glyph minus toán học thường
thiếu nên dùng dấu "-".
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE = Path(__file__).resolve().parent.parent
ASSETS = BASE / "assets"
W, H = 3840, 1976
M = 84  # lề

# ---- PALETTE: sửa cho từng báo cáo. Ví dụ: công nghiệp vật liệu ----
PRIMARY = (0, 75, 54)      # doanh nghiệp, kết luận chính
POSITIVE = (8, 118, 90)    # kết quả tích cực
FORECAST = (201, 151, 50)  # dự phóng, nhấn (nét đứt = dự phóng)
FORECAST_D = (160, 116, 38)
RISK = (181, 76, 61)       # CHỈ rủi ro, suy giảm, thiếu hụt
RISK_L = (248, 231, 226)
EXTERNAL = (62, 92, 110)   # đối thủ, ngân hàng, thị trường, bội số
EXTERNAL_L = (226, 235, 241)
MATERIAL = (176, 132, 84)  # chất liệu ngành: nguyên liệu, dự án
MATERIAL_L = (243, 232, 214)
REF = (106, 122, 128)      # tham chiếu, danh định
REF_L = (231, 236, 238)
INK = (20, 45, 49)
MUTED = (90, 107, 100)
LINE = (203, 219, 210)
CREAM = (251, 243, 223)
LIGHT = (237, 245, 240)
WHITE = (255, 255, 255)

SERIF = str(BASE / "fonts/SourceSerif4-Bold.ttf")
SANS = str(BASE / "fonts/IBMPlexSans.ttf")


def FS(s, w=700):
    """Serif đậm — tiêu đề nhận định."""
    f = ImageFont.truetype(SERIF, s)
    f.set_variation_by_axes([w, 40])
    return f


def F(s, w=400):
    """Sans — nội dung, biểu đồ, KPI. Thân chữ >=29, chú thích >=25."""
    f = ImageFont.truetype(SANS, s)
    f.set_variation_by_axes([w, 100])
    return f


def num(v, dec=2):
    """Số tiếng Việt: 1.234,56"""
    s = f"{v:,.{dec}f}"
    return s.replace(",", "\0").replace(".", ",").replace("\0", ".")


def scale(value, axis_max, plot_w):
    """Mọi tọa độ biểu đồ đi qua đây. Thanh bắt đầu từ 0; không cắt thanh
    tại ngưỡng để giấu phần vượt — vượt trục thì nới trục."""
    return int(plot_w * value / axis_max)


class Page:
    def __init__(s, bg=WHITE):
        s.img = Image.new("RGB", (W, H), bg)
        s.d = ImageDraw.Draw(s.img, "RGBA")

    def wrap(s, t, f, width):
        out, cur = [], ""
        for word in t.split():
            x = (cur + " " + word).strip()
            if s.d.textlength(x, font=f) <= width:
                cur = x
            else:
                if cur:
                    out.append(cur)
                cur = word
        if cur:
            out.append(cur)
        return out

    def para(s, x, y, t, f, width, fill=INK, lh=None):
        lh = lh or int(f.size * 1.32)
        for line in s.wrap(t, f, width):
            s.d.text((x, y), line, font=f, fill=fill)
            y += lh
        return y

    def headline(s, h1, h2, sub=None, size=96):
        """Tiêu đề nhận định hai màu: phần thường + cụm nhấn."""
        f = FS(size)
        while s.d.textlength(h1 + h2, font=f) > W - 2 * M and f.size > 54:
            f = FS(f.size - 3)
        s.d.text((M, 14), h1, font=f, fill=INK)
        s.d.text((M + s.d.textlength(h1, font=f), 14), h2, font=f,
                 fill=FORECAST_D)
        y = 14 + int(f.size * 1.22)
        if sub:
            s.d.text((M, y), sub, font=F(31, 500), fill=MUTED)
            y += 52
        return y

    def photo(s, im, box, r=18, scrim=0):
        """Ảnh asset (không chữ) cắt vừa khung; scrim>0 làm tối dần xuống
        dưới để đặt chữ chồng lên được."""
        x, y, w, h = box
        im = ImageOps.fit(im.convert("RGB"), (w, h), Image.LANCZOS)
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), r, fill=255)
        s.img.paste(im, (x, y), mask)
        if scrim:
            ov = Image.new("RGBA", (w, h), (0, 40, 30, 0))
            od = ImageDraw.Draw(ov)
            for i in range(h):
                a = int(scrim * 255 * max(0, (i / h - 0.35)) / 0.65)
                od.line((0, i, w, i), fill=(0, 38, 28, a))
            s.img.paste(Image.alpha_composite(
                s.img.crop((x, y, x + w, y + h)).convert("RGBA"), ov
            ).convert("RGB"), (x, y), mask)
        s.d = ImageDraw.Draw(s.img, "RGBA")

    def card(s, box, fill=LIGHT, r=22, outline=None):
        s.d.rounded_rectangle(box, r, fill=fill, outline=outline,
                              width=2 if outline else 1)

    def kpi(s, x, y, val, label, col=PRIMARY, vsize=110, lsize=30, w=700):
        """Số neo lớn + nhãn. Không bọc trong badge hay chip."""
        s.d.text((x, y), val, font=F(vsize, 700), fill=col)
        s.para(x, y + int(vsize * 1.12), label, F(lsize, 500), w, MUTED,
               int(lsize * 1.3))

    def arrow(s, x0, y, x1, col=FORECAST, wd=7):
        s.d.line((x0, y, x1 - 18, y), fill=col, width=wd)
        s.d.polygon([(x1, y), (x1 - 24, y - 13), (x1 - 24, y + 13)], fill=col)

    def chain(s, x, y, steps, total_w, fs=34, sub_fs=27):
        """Chuỗi nguyên nhân -> cơ chế -> hệ quả. steps=[(tiêu đề, dòng phụ)]"""
        n = len(steps)
        gap = 64
        bw = (total_w - gap * (n - 1)) // n
        for i, (t, sub) in enumerate(steps):
            bx = x + i * (bw + gap)
            s.para(bx, y, t, F(fs, 700), bw, INK, int(fs * 1.25))
            if sub:
                s.para(bx, y + int(fs * 2.6), sub, F(sub_fs, 400), bw, MUTED,
                       int(sub_fs * 1.3))
            if i < n - 1:
                s.arrow(bx + bw + 8, y + fs // 2, bx + bw + gap - 8)

    def dashed_vline(s, x, y0, y1, col=RISK, wd=4, dash=14, gap=10):
        """Đường tham chiếu: giá hiện tại, điểm hòa vốn, WACC..."""
        y = y0
        while y < y1:
            s.d.line((x, y, x, min(y + dash, y1)), fill=col, width=wd)
            y += dash + gap

    # --- Hàm theo loại slide -------------------------------------------
    def org_node(s, cx, y, w, title, sub="", col=PRIMARY, h=150):
        """Một nút org chart. Trả về (cx, y, y+h) để nối đường."""
        x = cx - w // 2
        s.card((x, y, x + w, y + h), WHITE, 16, col)
        s.d.rectangle((x, y, x + w, y + 10), fill=col)
        s.para(x + 28, y + 30, title, F(34, 700), w - 56, INK, 42)
        if sub:
            s.para(x + 28, y + h - 58, sub, F(27, 400), w - 56, MUTED, 34)
        return cx, y, y + h

    def org_link(s, parent, child, label="", associate=False):
        """Nối nút mẹ -> nút con bằng đường gấp khúc; nhãn là tỷ lệ sở hữu.
        associate=True (liên kết) vẽ nét đứt để khác công ty con."""
        px, _, py1 = parent
        cx, cy0, _ = child
        mid = (py1 + cy0) // 2
        col = REF if associate else PRIMARY
        pts = [(px, py1), (px, mid), (cx, mid), (cx, cy0)]
        for a, b in zip(pts, pts[1:]):
            if associate and a[0] == b[0]:
                s.dashed_vline(a[0], min(a[1], b[1]), max(a[1], b[1]), col, 3)
            else:
                s.d.line((a, b), fill=col, width=3)
        if label:
            s.d.text((cx + 14, mid + 8), label, font=F(28, 700), fill=col)

    def timeline(s, x, y, w, events, year_min=None, year_max=None):
        """Timeline có trục thời gian THẬT: vị trí mốc theo năm, không cách
        đều. events=[(năm, sự kiện, ý nghĩa)] — nhãn luân phiên trên/dưới."""
        years = [e[0] for e in events]
        lo = year_min if year_min is not None else min(years)
        hi = year_max if year_max is not None else max(years)
        s.d.line((x, y, x + w, y), fill=PRIMARY, width=5)
        s.arrow(x + w - 60, y, x + w, PRIMARY, 5)
        for i, (yr, title, why) in enumerate(events):
            ex = x + int(w * (yr - lo) / max(1, hi - lo))
            s.d.ellipse((ex - 13, y - 13, ex + 13, y + 13), fill=FORECAST,
                        outline=WHITE, width=4)
            up = i % 2 == 0
            ty = y - 300 if up else y + 60
            s.d.line((ex, y + (-20 if up else 20), ex,
                      y + (-56 if up else 56)), fill=REF, width=3)
            s.d.text((ex, ty), str(yr), font=F(44, 700), fill=PRIMARY)
            s.para(ex, ty + 58, title, F(31, 700), 460, INK, 40)
            s.para(ex, ty + 142, why, F(27, 400), 460, MUTED, 36)

    def source(s, text):
        s.d.text((M, H - 52), text, font=F(25, 400), fill=(130, 144, 138))

    def save(s, path):
        s.img.save(path)
        print(path)
        return path
