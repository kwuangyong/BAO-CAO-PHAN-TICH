"""Trang phân tích 16:9 dạng SVG. Dùng số liệu đã đối chiếu, cùng đơn vị trong từng đồ thị."""
from html import escape
from math import isfinite
from pathlib import Path

# Màu chữ đậm riêng với từng ngành. Màu nhấn chỉ dành cho dự phóng.
PALETTES = {
    "oil": ("#103846", "#A64D15", "#FAEFE5"),
    "paper": ("#074C36", "#895B0B", "#FCF5E3"),
    "bank": ("#123866", "#006B69", "#E5F5F2"),
    "power": ("#0B4858", "#316C31", "#EEF6E9"),
    "property": ("#193E33", "#8A5418", "#FAF3E5"),
}


def comparison(*, sector, section, title, summary, periods, forecast_start,
               metrics, note, source):
    """Hai đồ thị cột độc lập. None là kỳ thiếu, không thay bằng số 0."""
    if len(metrics) != 2 or not 2 <= len(periods) <= 7:
        raise ValueError("Cần hai chỉ tiêu và 2–7 kỳ, chia trang nếu nhiều hơn")
    if not 0 <= forecast_start <= len(periods):
        raise ValueError("Vị trí bắt đầu dự phóng không hợp lệ")
    ink, accent, tint = PALETTES[sector]
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080">
    <title>{escape(title)}</title>
    <defs><pattern id="estimate" width="10" height="10" patternUnits="userSpaceOnUse">
    <rect width="10" height="10" fill="{tint}"/><path d="M0 10L10 0" stroke="{accent}" stroke-width="3"/></pattern></defs>
    <rect width="1920" height="1080" fill="white"/>''']
    add = out.append

    def label(x, y, txt, size, color=ink, weight=500, anchor="start", serif=False):
        font = "Georgia, DejaVu Serif, serif" if serif else "Arial, Liberation Sans, sans-serif"
        add(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(txt))}</text>')

    label(72, 65, section, 23, accent, 700)
    add(f'<path d="M72 90H1848" stroke="{ink}" stroke-width="2"/>')
    label(72, 166, title, 49, ink, 700, serif=True)
    if (not isinstance(summary, (list, tuple)) or not 1 <= len(summary) <= 2
            or any(not isinstance(line, str) or not line.strip() for line in summary)):
        raise ValueError("Cần phân tích phía trên trong 1–2 dòng của mẫu này")
    if not source or not source.strip():
        raise ValueError("Thiếu nguồn dữ liệu")
    if metrics[0][1] == metrics[1][1] and list(metrics[0][2]) == list(metrics[1][2]):
        raise ValueError("Hai đồ thị trùng chuỗi và đơn vị, cần bằng chứng bổ sung")
    if not any(v is not None for _, _, values in metrics for v in values[:forecast_start]):
        raise ValueError("Cần mốc thực tế để đối chiếu dự phóng")
    for i, line in enumerate(summary):
        label(72, 227 + 40*i, line, 29, "#293E45")
    for j, (name, unit, values) in enumerate(metrics):
        valid = [v for v in values if v is not None]
        if len(values) != len(periods) or len(valid) < 2 or not all(isfinite(v) for v in valid):
            raise ValueError("Kiểm tra dữ liệu và số kỳ")
        left = 72 + 918*j
        label(left, 373, name, 34, ink, 700)
        label(left, 412, unit, 23, "#425663")
        lo, hi = min(0, min(valid)), max(0, max(valid))
        scale = 320 / (hi-lo or 1)
        zero = 485 + hi*scale
        add(f'<path d="M{left} {zero}h858" stroke="#85969A" stroke-width="2"/>')
        step = 858 / len(periods)
        for i, (period, value) in enumerate(zip(periods, values)):
            center = left + step*(i+.5)
            future = i >= forecast_start
            label(center, 861, str(period)+("F" if future else ""), 23, accent if future else ink, 600, "middle")
            if value is None:
                label(center, 650, "—", 28, "#53676C", 500, "middle")
                continue
            top = zero - value*scale
            color = "#A32C2C" if value < 0 else accent if future else ink
            fill = "url(#estimate)" if future else color
            add(f'<rect x="{center-step*.29}" y="{min(top,zero)}" width="{step*.58}" height="{abs(value*scale)}" fill="{fill}"/>')
            label(center, top + (30 if value < 0 else -14), f"{value:,}".replace(",", " ").replace(".", ",").replace(" ", "."), 25, color, 700, "middle")
    label(72, 961, note, 26, ink, 700)
    label(72, 1042, source, 20, "#425663")
    return "\n".join(out + ["</svg>"])


if __name__ == "__main__":
    import json
    import sys
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    Path(sys.argv[2]).write_text(comparison(**data), encoding="utf-8")
