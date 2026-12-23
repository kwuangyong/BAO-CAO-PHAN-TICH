# Palette 20th đọc từ code sản phẩm thực tế

Chỉ là palette của hai sản phẩm 20th hiện hành; không áp mã màu này thay mọi theme slide và không suy diễn sổ tay master. Trích nguyên văn khai báo an toàn, chưa chạy chương trình.

## 1 ASEANSC_BAN_TIN_SANG_TRUA_CHIEU_FINAL_V34_20TH_FIXED_EXPORT.py

```python
APP_VERSION = "V34 - ASEANSC 20th Anniversary"
CANVAS_SIZE = 1248
EXPORT_DIR = Path(r"I:\My Drive\Daily\SANG")
C_POS = "#007A2F"
C_NEG = "#E11414"
E_BG = "#FFFFFF"
E_PANEL = "#FFFFFF"
E_SOFT = "#FFF5F6"
E_SOFT_2 = "#FDE9EC"
E_RED = "#C80016"
E_DEEP_RED = "#970010"
E_RED_2 = "#E24A5A"
E_RED_3 = "#B93847"
E_BORDER = "#E6B7BD"
E_RULE = "#ECEDEF"
E_TEXT = "#151515"
E_MUTED = "#6B7280"
```

## HOSE_Index_Calendar_V5_ASEANSC_20TH.py

```python
AUTO_EXPORT_DIR = os.environ.get("HOSE_CALENDAR_EXPORT_DIR", r"I:\My Drive\Daily\SANG" if os.name == "nt" else str(Path(__file__).resolve().parent))
C = {
    "bg_top":"#FFFFFF", "bg_bottom":"#FFFFFF", "surface":"#FFFFFF",
    "panel":"#FCF9F9", "panel_2":"#F2F4F7", "panel_hi":"#FFF5F6",
    "shadow":"#EEE7E5", "grid":"#E5D9D8", "grid_soft":"#EEE7E5",
    "green":"#970010", "gold":"#A3782E", "black":"#111111",
    "muted":"#667085", "green_soft":"#FFF5F6", "gold_soft":"#FAF5E9",
    "gray_soft":"#F2F4F7", "white":"#FFFFFF", "purple":"#45209A",
    "purple_soft":"#F6F0FF", "red":"#C80016", "header_gold":"#EAD69B",
    "header_border":"#C7A46B", "header_dark":"#650B0C",
}
```
