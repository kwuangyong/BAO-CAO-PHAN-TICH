# Cơ sở dữ liệu Driver – KPI – Proxy Map Việt Nam

## Trạng thái kiểm định
- Phiên bản: 2.0
- Ngày tạo: 12/07/2026
- SQLite integrity check: **ok**
- Nhóm ngành: **5**
- Ngành: **24**
- Tổng quan ngành: **24 dòng**
- Master Driver–KPI–Proxy: **121 dòng**
- Hướng dẫn phương pháp: **10 mục**
- ID trùng: **0**
- KPI rỗng: **0**

## Cấu trúc dữ liệu

### `industry_driver_summary`
Bảng tổng quan theo ngành:
Driver cốt lõi → KPI trọng yếu → KPI trực tiếp → Proxy tại Việt Nam → Mapping model → Trọng tâm định giá.

### `driver_kpi_proxy_map`
Bảng master chi tiết 121 biến:
Nhóm Driver → KPI cần dự báo → Proxy chính/xác nhận → loại proxy → nguồn → độ trễ → mapping → độ tin cậy → rủi ro.

### `proxy_register_template`
Template chuẩn để áp dụng cho từng mã cổ phiếu và từng model.

### `methodology_guide`
Nguyên tắc sử dụng và kiểm soát model risk.

## Ví dụ truy vấn

```sql
SELECT *
FROM vw_proxy_search
WHERE nganh = 'Ngân hàng';

SELECT nganh, kpi_bien_can_du_bao, proxy_chinh, mapping_vao_model
FROM driver_kpi_proxy_map
WHERE nhom_driver = 'Biên lợi nhuận / chi phí đơn vị';

SELECT *
FROM driver_kpi_proxy_map
WHERE do_tin_cay IN ('A', 'A/B')
ORDER BY nganh, id;
```
