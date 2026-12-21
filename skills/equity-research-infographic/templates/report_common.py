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


def smoothstep(t):
    """Đường cong chữ S 0..1. Dùng cho mọi dải chuyển ảnh: tuyến tính tạo
    hai vệt gãy sáng ở hai đầu dải mà mắt bắt được ngay."""
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def sample_dark_color(img, side="left", frac=0.25):
    """Màu nền lấy từ chính ảnh: trung bình của nhóm điểm tối nhất ở phía
    sẽ tan. Nền cùng họ màu với ảnh thì dải chuyển chỉ phải làm tối đi,
    không phải bắc cầu giữa hai màu xa nhau. Kéo kết quả về màu chủ đạo
    của báo cáo trước khi dùng nếu nó lệch nhận diện."""
    im = img.convert("RGB")
    w, h = im.size
    box = (0, 0, int(w * frac), h) if side == "left" else (int(w * (1 - frac)), 0, w, h)
    px = list(im.crop(box).resize((80, 80)).getdata())
    px.sort(key=lambda c: sum(c))
    dark = px[:max(1, len(px) // 8)]
    return tuple(sum(c[i] for c in dark) // len(dark) for i in range(3))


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

    # --- Bìa: hòa ảnh vào background -----------------------------------
    # Cấm: khung ảnh dán nền, mép cắt cứng, bo góc ảnh bìa. Xem
    # references/visual-brief-va-bia.md cho cách chọn kỹ thuật.
    def cover_full_bleed(s, img, scrim_color=None, side="left",
                         strength=0.92, clear_from=0.62, foot=0.55):
        """Ảnh kín cả trang + gradient scrim đậm dần về phía đặt chữ.

        clear_from: từ tỷ lệ này trở đi (tính từ phía chữ) ảnh gần như
        nguyên vẹn. foot: độ đậm scrim thêm ở chân trang, 0 để tắt.
        scrim_color mặc định lấy từ vùng tối của chính ảnh."""
        im = ImageOps.fit(img.convert("RGB"), (W, H), Image.LANCZOS)
        col = scrim_color or sample_dark_color(im, side)
        s.img.paste(im, (0, 0))
        ov = Image.new("RGBA", (W, H), col + (0,))
        alpha = Image.new("L", (W, H), 0)
        ad = ImageDraw.Draw(alpha)
        for x in range(W):
            t = x / W if side == "left" else 1 - x / W
            a = strength * (1 - smoothstep(t / clear_from)) if t < clear_from else 0.0
            ad.line((x, 0, x, H), fill=int(255 * a))
        if foot:
            for y in range(H):
                t = y / H
                if t > 0.62:
                    a = int(255 * foot * smoothstep((t - 0.62) / 0.38))
                    row = alpha.crop((0, y, W, y + 1))
                    alpha.paste(Image.eval(row, lambda v, a=a: max(v, a)), (0, y))
        ov.putalpha(alpha)
        s.img.paste(Image.alpha_composite(s.img.convert("RGBA"), ov).convert("RGB"), (0, 0))
        s.d = ImageDraw.Draw(s.img, "RGBA")
        return col

    def cover_side_fade(s, img, bg=None, fade_start=0.38, fade_end=0.62,
                        side="right"):
        """Masking tan một phía: nền phẳng một phần trang, ảnh tan dần vào
        nền qua dải chuyển mềm. Dải chuyển nên rộng 15-25% chiều ngang;
        hẹp hơn 5% đọc thành mép mờ, vẫn là mép.

        side='right' nghĩa là ảnh ở phải, chữ ở trái. fade_start/fade_end
        là tỷ lệ chiều ngang nơi ảnh bắt đầu lộ và rõ hẳn."""
        im = ImageOps.fit(img.convert("RGB"), (W, H), Image.LANCZOS)
        col = bg or sample_dark_color(im, "left" if side == "right" else "right")
        s.img.paste(Image.new("RGB", (W, H), col), (0, 0))
        mask = Image.new("L", (W, H), 0)
        md = ImageDraw.Draw(mask)
        for x in range(W):
            t = x / W if side == "right" else 1 - x / W
            a = smoothstep((t - fade_start) / max(1e-6, fade_end - fade_start))
            md.line((x, 0, x, H), fill=int(255 * a))
        s.img.paste(im, (0, 0), mask)
        s.d = ImageDraw.Draw(s.img, "RGBA")
        return col

    def text_zone_contrast(s, box):
        """Độ sáng (0-255) lớn nhất và trung bình dưới vùng chữ. Chữ sáng
        cần điểm SÁNG NHẤT đủ tối, không phải trung bình đủ tối."""
        x, y, w, h = box
        g = s.img.crop((x, y, x + w, y + h)).convert("L").resize((160, 90))
        px = list(g.getdata())
        px.sort()
        return {"p95": px[int(len(px) * 0.95)], "max": px[-1],
                "mean": sum(px) // len(px)}

    def seam_report(s, rows=(0.25, 0.5, 0.75), step=8, zone=(0.2, 0.8)):
        """Bước nhảy màu lớn nhất giữa hai cột kề nhau trên vài hàng ngang.
        Trong vùng chuyển của bìa, màu phải đi một chiều và từ từ; một
        bước nhảy lớn bất thường là mép cứng, kể cả khi mắt chưa thấy.
        zone giới hạn vào vùng chuyển, vì chi tiết thật trong ảnh (mép
        máy, cửa sổ) cũng tạo bước nhảy lớn mà không phải lỗi."""
        out = []
        for r in rows:
            y = int(H * r)
            prev, worst = None, (0, 0)
            for x in range(int(W * zone[0]), int(W * zone[1]), step):
                c = s.img.getpixel((x, y))[:3]
                if prev is not None:
                    d = max(abs(c[i] - prev[i]) for i in range(3))
                    if d > worst[0]:
                        worst = (d, x)
                prev = c
            out.append({"row": r, "max_jump": worst[0], "at_x": worst[1],
                        "at_frac": round(worst[1] / W, 3)})
        return out

    def source(s, text):
        s.d.text((M, H - 52), text, font=F(25, 400), fill=(130, 144, 138))

    def save(s, path):
        s.img.save(path)
        print(path)
        return path
