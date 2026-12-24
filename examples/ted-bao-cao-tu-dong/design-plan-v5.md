# TED v4 — design plan (năm phần, sàn chữ 25/32, bỏ chân nguồn)

Khổ 3840×2160 (16:9), nền trắng, không badge/fill/khung, chữ charcoal. Mục lục institutional brokerage, đoạn văn phân tích sâu ở trên + tối thiểu hai đồ thị độc lập ở dưới mỗi trang phân tích.

## Thay đổi so v2
- Bỏ mọi trích dẫn tổ chức bên ngoài khỏi deck; trang 34 thành Dự báo ASEANSC tự xây, ghi rõ không có trung vị thị trường vì chưa có dự báo công khai về TED.
- Mục lục Equity Research | TED · UPCoM · 23/12/2026, chương/mục con hai cột chấm dẫn, cột phải thông tin cổ phiếu + ba kịch bản; bỏ dải ảnh và câu hỏi giật tít.
- Thêm backlog cầu nối, SOTP gồm Trung Kính, investability, cổ đông chiến lược OCG/Red One, governance, compliance, phụ lục IS/BS/CF hai trang, English summary một trang; bỏ SWOT để giữ 42 trang.
- Dự phóng 2027–2030 lõi + rail, vốn lưu động theo ngày, DCF lõi, độ nhạy EPS và reverse tại giá; peers mở rộng Nhật/toàn cầu.
- PDF có lớp chữ ẩn search/copy được, kiểm chứng pdftotext.

## Palette ngữ nghĩa
- Xanh thép cầu #0F4C75: TED/kết luận. Xanh ngọc: đường sắt/metro/tích cực. Vàng tín hiệu: dự phóng/catalyst kèm gạch chéo. Nâu đất: khảo sát/thiểu số. Đỏ chỉ rủi ro/thiếu hụt.

## Bản đồ trang và họ bố cục

| Trang | Slug | Họ bố cục | Loại | Điểm nhấn |
|---:|---|---|---|---|
| 01 | bia | full-bleed-cover | cover | có |
| 02 | muc-luc | toc-institutional | toc |  |
| 03 | tom-tat | hero-kpi | summary | có |
| 04 | luan-diem | thesis-photo | thesis | có |
| 05 | driver-kpi-proxy | driver-kpi-proxy | diagram | có |
| 06 | ho-so | profile-photo | profile | có |
| 07 | workflow | workflow-photo | diagram | có |
| 08 | co-cau | org-chart | org | có |
| 09 | lich-su | timeline-photo | timeline | có |
| 10 | nganh-dau-tu-cong | sector-split | analysis |  |
| 11 | quy-hoach | planning-strip | diagram | có |
| 12 | hop-dong-ky | contract-duo | analysis |  |
| 13 | tv02 | package-hero | project | có |
| 14 | metro | metro-duo | analysis |  |
| 15 | backlog | backlog-bridge | analysis | có |
| 16 | nang-luc | capability-photo | analysis |  |
| 17 | doanh-thu-bien | history-bars | analysis |  |
| 18 | mua-vu-ke-hoach | seasonality | analysis |  |
| 19 | thieu-so | minority-bridge | analysis |  |
| 20 | dong-tien | cashflow-bridge | analysis |  |
| 21 | bang-can-doi | balance-scale | analysis |  |
| 22 | tien-khong-tu-do | giant-number | analysis | có |
| 23 | trung-kinh | project-scale | project | có |
| 24 | lich-su-tai-chinh | history-wide | analysis |  |
| 25 | du-phong | forecast-4y | analysis | có |
| 26 | dinh-gia | football-field | analysis | có |
| 27 | sotp | sotp-waterfall | analysis | có |
| 28 | do-nhay | sensitivity-eps | analysis | có |
| 29 | peers | peers-duo | analysis |  |
| 30 | catalyst-bridge | catalyst-bridge | valuation | có |
| 31 | du-bao-aseansc | aseansc-forecast | analysis |  |
| 32 | co-dong | shareholder-bars | analysis |  |
| 33 | investability | investability-duo | analysis | có |
| 34 | co-dong-chien-luoc | strategic-hero | project | có |
| 35 | governance | governance-duo | analysis |  |
| 36 | compliance | compliance-duo | analysis |  |
| 37 | co-tuc-von | dividend-capital | analysis |  |
| 38 | rui-ro-van-hanh | risk-ops | risk |  |
| 39 | rui-ro-tai-chinh | risk-fin | risk |  |
| 40 | lich-kiem-chung | verification-gantt | diagram | có |
| 41 | phu-luc-is | appendix-is | appendix |  |
| 42 | phu-luc-bs-cf | appendix-bs | appendix |  |
| 43 | english-summary | english-summary | appendix |  |
| 44 | nguon-gioi-han | appendix-sources-v2 | appendix |  |

## Chuẩn cứng đã áp
- Mỗi slide phân tích tối thiểu hai vùng bằng chứng định lượng độc lập; KPI/ảnh/icon không tính là bằng chứng.
- Luận điểm tích cực dứt khoát chương I, rủi ro chương VII riêng; kịch bản không xác suất/không bình quân/không giá mục tiêu/khuyến nghị.
- [ƯT]/[CKC] ghi ngay trên trang; ảnh AI ghi minh họa; dự phóng gạch chéo/vàng.
- QA render 1920×1080 và 1280×720; xem mắt contact sheet, mục lục, trang Red One và SOTP.
