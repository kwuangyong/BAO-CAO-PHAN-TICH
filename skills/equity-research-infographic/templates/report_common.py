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
INK = (20, 45, 49)         # charcoal của palette: văn bản chính trên nền sáng
MUTED = (74, 86, 82)       # xám đậm, không phải xám nhạt: ~6,9:1 trên kem
FORECAST_TEXT = (128, 92, 28)  # bản đậm để VIẾT chữ nhỏ; FORECAST chỉ để tô hình
REF_TEXT = (88, 104, 110)      # REF đủ cho nét, trượt 4,5:1 khi thành chữ 34 px
LINE = (203, 219, 210)
CREAM = (251, 243, 223)
LIGHT = (237, 245, 240)
WHITE = (255, 255, 255)

# ---- BỀ MẶT: thân báo cáo trắng sạch (SKILL.md mục 5) ----
# Nền màu theo chương đã thử thật và bị chê rối. Màu nằm ở panel tiết chế,
# chart, ảnh quy trình và icon; PANEL gánh một cụm bằng chứng, DARK là số neo
# hoặc kết luận, và chỉ bìa với trang luận điểm được giữ bề mặt đậm. Trang
# thiếu điểm nhấn thì thêm hình/panel, không sơn lại nền.
PAPER = WHITE
PANEL = LIGHT
DARK = PRIMARY
ON_DARK = CREAM          # chữ trên panel đậm: kem của palette, không trắng thuần
MUTED_ON_PAPER = (80, 84, 72)
MUTED_ON_DARK = (196, 208, 198)
SOURCE_INK = MUTED  # dòng nguồn nhỏ nên càng không được nhạt: vẫn 4,5:1

# ---- FORMAT CHUNG LINH HOẠT (references/format-chung-linh-hoat.md) ----
# Chuẩn đọc dùng chung, không phải template bố cục: ngành và loại slide vẫn
# quyết định hình, màu và cách chia đất. Thang phán xét bằng px hiệu dụng khi
# xem toàn trang (1920 = 0,50 canvas, 1280 = 0,333), nên thân 38 còn 12,7 px
# và chú thích 33 còn 11 px ở 1280x720. Chạm sàn mà vẫn không vừa thì thu hồi
# đất chết, biên tập hoặc chia trang; không thu nhỏ chữ để ép khung.
TYPE = {           # cỡ làm việc bình thường trên canvas 3840
    "cover": 180, "title": 96, "standfirst": 42, "kicker": 34,
    "panel_title": 48, "body": 40, "lead": 42,
    "kpi": 152, "kpi_sub": 92, "kpi_label": 36,
    "value_label": 38, "axis_label": 36, "unit": 34,
    "table_head": 38, "table_cell": 38, "table_dense": 36,
    "caption": 34, "marker": 38, "source": 31,
}
TYPE_FLOOR = {     # sàn cứng; text_qa() coi dưới sàn là lỗi, không phải cảnh báo
    "cover": 132, "title": 80, "standfirst": 38, "kicker": 32,
    "panel_title": 42, "body": 38, "lead": 38,
    "kpi": 120, "kpi_sub": 72, "kpi_label": 34,
    "value_label": 36, "axis_label": 34, "unit": 33,
    "table_head": 36, "table_cell": 36, "table_dense": 34,
    "caption": 33, "marker": 36, "source": 30,
}
SPACE = {
    "margin": M, "gutter": 44, "panel_pad": 40, "title_gap": 40,
    "cluster_gap": 24, "item_gap": 30, "source_band": 96,
    "marker_d": 70, "line_main": 7, "line_ref": 4, "line_grid": 2,
}
VIEW_WIDTHS = (1920, 1280)  # QA toàn trang, không zoom, ở cả hai khổ


def effective_px(size, view_w):
    """Px người đọc thật sự thấy khi xem toàn trang ở chiều rộng view_w."""
    return round(size * view_w / W, 1)


def contrast_ratio(fg, bg):
    """Tỷ lệ tương phản WCAG của một cặp màu chữ/bề mặt. Thân, nhãn, chú
    thích, ô bảng và dòng nguồn cần >=4,5; chỉ tiêu đề đậm và KPI lớn >=3."""
    def lum(c):
        def chan(v):
            v = v / 255
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        r, g, b = (chan(v) for v in c[:3])
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    a, b = lum(fg), lum(bg)
    return round((max(a, b) + 0.05) / (min(a, b) + 0.05), 2)

SERIF = str(BASE / "fonts/SourceSerif4-Bold.ttf")
SANS = str(BASE / "fonts/IBMPlexSans.ttf")


def FS(s, w=700):
    """Serif đậm — tiêu đề nhận định."""
    f = ImageFont.truetype(SERIF, s)
    f.set_variation_by_axes([w, 40])
    return f


def F(s, w=400):
    """Sans — nội dung, biểu đồ, KPI. Lấy cỡ từ TYPE theo vai trò; sàn cứng
    nằm ở TYPE_FLOOR (thân 38, chú thích 33, nguồn 30 trên canvas 3840)."""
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
    def __init__(s, bg=PAPER):
        # Mặc định trắng sạch. Truyền bg đậm chỉ cho bìa và trang luận điểm.
        s.img = Image.new("RGB", (W, H), bg)
        s.d = ImageDraw.Draw(s.img, "RGBA")
        s.text_log = []  # hộp chữ cho QA tự động; xem text_qa()
        s.text_errors = []  # lỗi cắt cứng từ para()/clip(): chặn xuất PDF

    def log_text(s, role, size, box, text="", fg=None, bg=None):
        """Ghi một hộp chữ (x, y, x1, y1) kèm vai trò trong TYPE_FLOOR.
        para() tự gọi khi được truyền role=; chữ vẽ thẳng bằng s.d.text
        (nhãn trục, ô bảng, giá trị trên cột) thì gọi tay ở đây, vì chữ
        không ghi vai trò là chữ QA không đo được."""
        s.text_log.append({"role": role, "size": size, "box": tuple(box),
                           "text": text, "fg": fg, "bg": bg})
        return box

    def text_qa(s, source_band=None):
        """Phần QA chữ đo được: dưới sàn, tràn lề/dải nguồn, chữ chồng chữ,
        tương phản của cặp màu đã biết. Trả về danh sách lỗi; rỗng mới được
        xuất. Nó không thay việc xem toàn trang ở 1920 và 1280 bằng mắt."""
        band = SPACE["source_band"] if source_band is None else source_band
        errors = list(s.text_errors)
        for t in s.text_log:
            role, size, (x, y, x1, y1) = t["role"], t["size"], t["box"]
            name = f"{role} {size}px {t['text'][:40]!r}"
            floor = TYPE_FLOOR.get(role)
            if floor is None:
                errors.append(f"vai trò lạ {name}: dùng khóa của TYPE_FLOOR")
            elif size < floor:
                errors.append(
                    f"dưới sàn {name}: sàn {floor}, còn "
                    f"{effective_px(size, 1280)} px ở 1280; biên tập/chia trang")
            if x < 0 or y < 0 or x1 > W or y1 > H:
                errors.append(f"tràn trang {name}: hộp {t['box']}")
            elif role != "source" and y1 > H - band:
                errors.append(f"đè dải nguồn {name}: đáy {y1}, dải từ {H - band}")
            if t["fg"] and t["bg"]:
                need = 3.0 if role in ("cover", "title", "kpi") else 4.5
                got = contrast_ratio(t["fg"], t["bg"])
                if got < need:
                    errors.append(f"tương phản {got}:1 < {need}:1 ở {name}")
        for i, a in enumerate(s.text_log):
            for b in s.text_log[i + 1:]:
                ox = min(a["box"][2], b["box"][2]) - max(a["box"][0], b["box"][0])
                oy = min(a["box"][3], b["box"][3]) - max(a["box"][1], b["box"][1])
                if ox > 6 and oy > 6:
                    errors.append(
                        f"chữ chồng chữ: {a['role']} {a['text'][:30]!r} x "
                        f"{b['role']} {b['text'][:30]!r} ({ox}x{oy} px)")
        return errors

    def word_count(s, roles=("body", "lead", "standfirst")):
        """Số từ phần phân tích đã ghi, để so ngân sách từ theo loại trang."""
        return sum(len(t["text"].split()) for t in s.text_log
                   if t["role"] in roles)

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

    def para(s, x, y, t, f, width, fill=INK, lh=None, role=None, bg=None, max_lines=None):
        """Đoạn chữ; trả về y sau dòng cuối. Truyền role= (khóa của
        TYPE_FLOOR) để hộp chữ vào QA tự động, và bg= khi biết bề mặt để
        kiểm luôn tương phản."""
        lh = lh or int(f.size * 1.34)  # dấu chồng tiếng Việt cần >=1,30
        y0, lines = y, s.wrap(t, f, width)
        if max_lines and len(lines) > max_lines:
            # Không cắt bằng dấu ba chấm: ghi lỗi chặn và vẽ đủ để thấy chỗ
            # tràn. Sửa bằng biên tập, nới hộp, giảm ý hoặc chia trang.
            s.text_errors.append(
                f"chữ bị cắt: {len(lines)} dòng > hộp {max_lines} dòng ở {t[:60]!r}")
        for line in lines:
            s.d.text((x, y), line, font=f, fill=fill)
            y += lh
        if role and lines:
            widest = max(s.d.textlength(line, font=f) for line in lines)
            s.log_text(role, f.size,
                       (x, y0, int(x + widest), y0 + lh * (len(lines) - 1) + f.size),
                       t, fg=fill, bg=bg)
        return y

    def clip(s, t, f, width):
        """Một dòng phải vừa thật. Tràn thì ghi lỗi chặn thay vì cắt cụt âm
        thầm — hàm clip lặng lẽ là chỗ từng cho lọt hàng loạt nhãn cụt."""
        if s.d.textlength(t, font=f) > width:
            s.text_errors.append(f"chữ bị cắt (một dòng): {t[:60]!r}")
        return t

    def headline(s, h1, h2, sub=None, size=None, max_lines=2):
        """Tiêu đề nhận định hai màu: phần thường + cụm nhấn.

        Tiêu đề dài thì xuống dòng, không co chữ: cỡ chỉ lùi tới sàn 80 và
        quá max_lines dòng thì báo lỗi để viết lại kết luận ngắn hơn. Hàm cũ
        co tới 54 px, tức 18 px ở 1280 cho thứ quan trọng nhất trang."""
        size = size or TYPE["title"]
        words = [(w, INK) for w in h1.split()]
        words += [(w, FORECAST_D) for w in h2.split()]
        while True:
            f = FS(size)
            space = s.d.textlength(" ", font=f)
            lines, cur, cur_w = [], [], 0
            for w, col in words:
                ww = s.d.textlength(w, font=f)
                add = ww if not cur else cur_w + space + ww
                if cur and add > W - 2 * M:
                    lines.append(cur)
                    cur, cur_w = [(w, col)], ww
                else:
                    cur.append((w, col))
                    cur_w = add
            if cur:
                lines.append(cur)
            if len(lines) <= max_lines or size <= TYPE_FLOOR["title"]:
                break
            size -= 4
        if len(lines) > max_lines:
            raise ValueError(
                f"tiêu đề {len(lines)} dòng ở sàn {TYPE_FLOOR['title']} px: "
                "viết lại kết luận ngắn hơn, đừng co chữ")
        y = 14
        for line in lines:
            x = M
            for w, col in line:
                s.d.text((x, y), w, font=f, fill=col)
                x += s.d.textlength(w, font=f) + space
            y += int(f.size * 1.14)
        s.log_text("title", f.size, (M, 14, W - M, y), (h1 + " " + h2).strip())
        y += 10
        if sub:
            y = s.para(M, y, sub, F(TYPE["standfirst"], 500), W - 2 * M,
                       MUTED, int(TYPE["standfirst"] * 1.3), role="standfirst")
        return y + SPACE["title_gap"] - 16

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

    def kpi(s, x, y, val, label, col=PRIMARY, vsize=None, lsize=None, w=760,
            role="kpi"):
        """Số neo lớn + nhãn. Không bọc trong badge hay chip. role='kpi_sub'
        cho số phụ; sáu số cùng cỡ trung bình nghĩa là trang chưa chọn số neo."""
        vsize = vsize or TYPE[role]
        lsize = lsize or TYPE["kpi_label"]
        f = F(vsize, 700)
        s.d.text((x, y), val, font=f, fill=col)
        s.log_text(role, vsize,
                   (x, y, int(x + s.d.textlength(val, font=f)), y + vsize), val)
        return s.para(x, y + int(vsize * 1.14), label, F(lsize, 500), w, MUTED,
                      int(lsize * 1.3), role="kpi_label")

    def arrow(s, x0, y, x1, col=FORECAST, wd=7):
        s.d.line((x0, y, x1 - 18, y), fill=col, width=wd)
        s.d.polygon([(x1, y), (x1 - 24, y - 13), (x1 - 24, y + 13)], fill=col)

    def chain(s, x, y, steps, total_w, fs=None, sub_fs=None):
        """Chuỗi nguyên nhân -> cơ chế -> hệ quả. steps=[(tiêu đề, dòng phụ)].

        Mỗi bước tối đa khoảng 25 từ. Quá năm bước, hoặc bước nào cũng tràn
        bốn dòng ở cỡ thân chuẩn, thì gộp bước hoặc tách trang."""
        fs = fs or TYPE["lead"]
        sub_fs = sub_fs or TYPE_FLOOR["body"]
        n = len(steps)
        gap = 72  # gutter cộng mũi tên chức năng, không phải đất chết
        bw = (total_w - gap * (n - 1)) // n
        title_lh = int(fs * 1.22)
        rows = max(len(s.wrap(t, F(fs, 700), bw)) for t, _ in steps)
        bottom = y
        for i, (t, sub) in enumerate(steps):
            bx = x + i * (bw + gap)
            s.para(bx, y, t, F(fs, 700), bw, INK, title_lh, role="lead")
            if sub:
                bottom = max(bottom, s.para(
                    bx, y + rows * title_lh + 14, sub, F(sub_fs, 400), bw,
                    MUTED, int(sub_fs * 1.34), role="body"))
            if i < n - 1:
                s.arrow(bx + bw + 8, y + fs // 2, bx + bw + gap - 8)
        return bottom

    def dashed_vline(s, x, y0, y1, col=RISK, wd=4, dash=14, gap=10):
        """Đường tham chiếu: giá hiện tại, điểm hòa vốn, WACC..."""
        y = y0
        while y < y1:
            s.d.line((x, y, x, min(y + dash, y1)), fill=col, width=wd)
            y += dash + gap

    # --- Hàm theo loại slide -------------------------------------------
    def org_node(s, cx, y, w, title, sub="", col=PRIMARY, h=196):
        """Một nút org chart. Trả về (cx, y, y+h) để nối đường. Hơn ba tầng
        có chú thích thì tách trang, không thu nút và chữ cùng lúc."""
        x = cx - w // 2
        pad = 32
        s.card((x, y, x + w, y + h), WHITE, 16, col)
        s.d.rectangle((x, y, x + w, y + 10), fill=col)
        ty = s.para(x + pad, y + 32, title, F(TYPE["lead"], 700), w - 2 * pad,
                    INK, int(TYPE["lead"] * 1.2), role="lead")
        if sub:
            s.para(x + pad, max(ty + 6, y + h - 82), sub,
                   F(TYPE["caption"], 400), w - 2 * pad, MUTED,
                   int(TYPE["caption"] * 1.3), role="caption")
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
                s.dashed_vline(a[0], min(a[1], b[1]), max(a[1], b[1]), col,
                               SPACE["line_ref"])
            else:
                s.d.line((a, b), fill=col, width=SPACE["line_ref"])
        if label:
            f = F(TYPE["value_label"], 700)
            s.d.text((cx + 16, mid + 8), label, font=f,
                     fill=REF_TEXT if associate else col)
            s.log_text("value_label", f.size,
                       (cx + 16, mid + 8,
                        int(cx + 16 + s.d.textlength(label, font=f)),
                        mid + 8 + f.size), label)

    def timeline(s, x, y, w, events, year_min=None, year_max=None,
                 max_events=8, label_w=540):
        """Timeline có trục thời gian THẬT: vị trí mốc theo năm, không cách
        đều. events=[(năm, sự kiện, ý nghĩa)] — nhãn luân phiên trên/dưới.

        Mỗi mốc tối đa khoảng 30 từ. Hơn max_events mốc có chữ đầy đủ thì
        gộp mốc phụ thành dải giai đoạn, tách làn, hoặc chia trang; hàm báo
        lỗi thay vì chồng nhãn rồi để QA 1280 phát hiện hộ."""
        if len(events) > max_events:
            raise ValueError(
                f"timeline {len(events)} mốc > {max_events}: gộp giai đoạn, "
                "tách làn pháp lý/xây dựng/dòng tiền, hoặc chia trang")
        years = [e[0] for e in events]
        lo = year_min if year_min is not None else min(years)
        hi = year_max if year_max is not None else max(years)
        s.d.line((x, y, x + w, y), fill=PRIMARY, width=6)
        s.arrow(x + w - 60, y, x + w, PRIMARY, 6)
        for i, (yr, title, why) in enumerate(events):
            ex = x + int(w * (yr - lo) / max(1, hi - lo))
            s.d.ellipse((ex - 15, y - 15, ex + 15, y + 15), fill=FORECAST,
                        outline=WHITE, width=4)
            up = i % 2 == 0
            lx = min(max(x, ex), x + w - label_w)  # nhãn cuối không tràn mép
            title_f, why_f = F(TYPE["lead"], 700), F(TYPE_FLOOR["body"], 400)
            block = (64 + len(s.wrap(title, title_f, label_w)) * 52 + 10
                     + len(s.wrap(why, why_f, label_w)) * 51)
            ty = y - 64 - block if up else y + 64
            s.d.line((ex, y + (-22 if up else 22), ex,
                      y + (-60 if up else 60)), fill=REF, width=4)
            yf = F(52, 700)
            s.d.text((lx, ty), str(yr), font=yf, fill=PRIMARY)
            s.log_text("value_label", yf.size,
                       (lx, ty, int(lx + s.d.textlength(str(yr), font=yf)),
                        ty + yf.size), str(yr))
            by = s.para(lx, ty + 64, title, title_f, label_w, INK, 52,
                        role="lead")
            s.para(lx, by + 10, why, why_f, label_w, MUTED, 51, role="body")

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

    def source(s, text, bg=PAPER):
        """Dòng nguồn trong dải đã dự trữ của lưới, tối đa hai dòng. Cỡ 31 và
        SOURCE_INK đạt 4,5:1; bản cũ 25 px xám nhạt chỉ khoảng 3:1 và còn
        8,3 px ở 1280. Chật thì cắt nội dung phía trên, không ăn dải này."""
        f = F(TYPE["source"], 500)
        lines = s.wrap(text, f, W - 2 * M)
        if len(lines) > 2:
            raise ValueError("dòng nguồn quá hai dòng: rút gọn nguồn/phạm vi")
        lh = int(f.size * 1.28)
        y = H - 18 - lh * len(lines)
        s.para(M, y, text, f, W - 2 * M, SOURCE_INK, lh, role="source", bg=bg)

    def save(s, path):
        s.img.save(path)
        print(path)
        return path


def assert_text_clean(pages):
    """Cổng chặn chữ: còn lỗi cắt/chồng/tràn/dưới sàn thì ném lỗi và người
    gọi không được xuất PDF (đồng thời xóa PDF cũ cùng tên). PDF chỉ tồn tại
    khi 0 lỗi chặn."""
    errors = [e for pg in pages for e in pg.text_qa()]
    if errors:
        raise RuntimeError(
            f"Cổng chặn chữ trượt ({len(errors)} lỗi), không xuất PDF:\n- "
            + "\n- ".join(errors[:40]))
    return []
