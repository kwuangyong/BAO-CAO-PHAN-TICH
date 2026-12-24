# Bảng thuật ngữ Việt hóa cho mặt báo cáo

Chuẩn chốt ngày 24/12/2026: dùng ít thuật ngữ tiếng Anh trên mặt báo cáo
(peers, catalyst, governance, driver... đều phải Việt hóa). Chuẩn này đã
được áp dụng thử trên một báo cáo hoàn chỉnh và quét toàn văn cho kết quả
0 thuật ngữ tiếng Anh còn sót, số liệu không đổi.

## Nguyên tắc

1. Mặt báo cáo (tiêu đề, nhãn biểu đồ, chú thích, mục lục, đoạn văn): ưu
   tiên tiếng Việt theo bảng quy đổi dưới đây.
2. Chỉ giữ: tên riêng (mã cổ phiếu, HOSE, EVN, ASEANSC...), viết tắt phổ
   biến không có bản dịch gọn (DCF, WACC, EPS, P/E, P/B, EV/EBITDA,
   EBITDA, Qc/Qm/Pc, MW, kWh), và thuật ngữ kỹ thuật đã ghi rõ nghĩa tiếng
   Việt ngay cạnh lần đầu xuất hiện (PPA — hợp đồng mua bán điện).
3. Tên file, tên biến, mã nguồn và ghi chú nội bộ giữ tiếng Anh bình
   thường; quy tắc chỉ áp cho chữ người đọc nhìn thấy.
4. Trong tài liệu skill, tên loại biểu đồ có thể ghi tiếng Việt trước,
   tiếng Anh trong ngoặc một lần để tra cứu (ví dụ: biểu đồ cầu nối
   (waterfall)); nhãn trên trang chỉ dùng tiếng Việt.
5. QA trước khi xuất: quét text PDF với danh sách thuật ngữ cấm ở cuối
   file này, kết quả phải bằng 0 (trừ tên riêng/viết tắt được giữ ở mục 2).

## Bảng quy đổi đã dùng và kiểm chứng

| Tiếng Anh | Tiếng Việt trên mặt báo cáo |
|---|---|
| equity research | nghiên cứu cổ phiếu |
| peers / peer group | doanh nghiệp so sánh / nhóm so sánh |
| catalyst | sự kiện xúc tác |
| catalyst-to-valuation bridge | cầu nối sự kiện – định giá |
| driver | động lực |
| proxy | biến đại diện |
| driver–KPI–proxy map | bản đồ động lực và chỉ tiêu |
| governance | quản trị doanh nghiệp |
| free float | cổ phiếu tự do chuyển nhượng |
| workflow | quy trình |
| room (ngoại) | giới hạn sở hữu nước ngoài / dư địa còn lại |
| ADTV | khối lượng khớp bình quân |
| CFO | dòng tiền hoạt động |
| capex | chi đầu tư |
| TTM | 12 tháng gần nhất |
| ASP | giá bán bình quân |
| coverage | độ phủ phân tích |
| consensus | đồng thuận thị trường |
| ESG | trách nhiệm môi trường – xã hội |
| ERP | phần bù rủi ro cổ phiếu |
| blended tax rate | thuế suất bình quân |
| terminal value / terminal period | giá trị cuối kỳ / giai đoạn cuối kỳ |
| EV (enterprise value) | giá trị doanh nghiệp |
| falsification | điều kiện bác bỏ luận điểm |

## Bảng quy đổi bổ sung cho các báo cáo sau

| Tiếng Anh | Tiếng Việt đề xuất |
|---|---|
| football field | dải định giá so sánh |
| waterfall chart | biểu đồ cầu nối |
| heatmap | bảng nhiệt (độ nhạy) |
| dashboard | bảng tổng hợp |
| checklist | danh sách kiểm tra |
| timeline | dòng thời gian |
| backlog | giá trị hợp đồng chưa thực hiện (không gọi là doanh thu chắc chắn) |
| ramp-up | tăng dần sản lượng/công suất |
| moat | lợi thế cạnh tranh bền vững |
| investment thesis | luận điểm đầu tư |
| sensitivity | độ nhạy |
| scenario | kịch bản |
| outlook | triển vọng |
| guidance | kế hoạch công bố của doanh nghiệp |
| stakeholder | bên liên quan |
| value chain | chuỗi giá trị |
| upside / downside | dư địa tăng / rủi ro giảm |
| trigger | ngưỡng kích hoạt / dấu hiệu cảnh báo |
| insight | nhận định (lồng vào mạch văn, không ghi nhãn) |
| summary | tóm tắt |
| appendix | phụ lục |
| premium / discount (định giá) | phần bù / chiết khấu |

## Danh sách quét QA mặt báo cáo

Quét text của PDF bản xuất với các từ sau; kết quả phải bằng 0, trừ tên
riêng của tài liệu (ví dụ ASEANSC Outlook 2027) và viết tắt được giữ ở
nguyên tắc 2:

peers, catalyst, governance, driver, proxy, falsification, free float,
equity research, workflow, room, capex, CFO, ESG, ADTV, TTM, coverage,
consensus, ERP, ASP, blend, terminal, premium, discount, scenario,
sensitivity, summary, thesis, timeline, insight, highlight, checklist,
trigger, dashboard, heatmap, waterfall, football field, backlog, moat,
guidance, stakeholder, outlook.
