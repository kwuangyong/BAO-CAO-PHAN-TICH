# Dàn trang báo cáo trên màn hình

## Chọn cách kể theo từng mã

Ghi một câu kết luận có kỳ so sánh, một bằng chứng chính và điều kiện khiến kết luận thay đổi. Mở bản thu nhỏ 1280 px. Người đọc cần thấy ngay chỉ tiêu nào thay đổi và thay đổi bao nhiêu.

| Câu hỏi | Cách dàn trang | Màu và ảnh |
|---|---|---|
| Tài sản nào tạo giá trị? | Bìa ít chữ, mã lớn, tên và chủ đề trên vùng tối | Ảnh tràn mép, ánh sáng dẫn về tài sản |
| Ai sở hữu và kiểm soát? | Sơ đồ tổ chức. Tỷ lệ trên đường nối, đơn vị ngoài hợp nhất tách nhóm | Phân biệt đường sở hữu với dòng hàng bằng kiểu nét |
| Doanh nghiệp thay đổi thế nào? | Timeline, nhóm các giai đoạn, ảnh tại bước ngoặt | Ghi rõ tương lai bằng nét đứt và mốc kế hoạch |
| Dòng vật chất tạo lợi nhuận thế nào? | Một hình toàn tuyến, 3–5 điểm đánh số, KPI sát công đoạn, kết luận về chi phí hoặc biên | Minh họa liền mạch như dây chuyền thay cho dãy ảnh cắt nhỏ |
| Kết quả và động lực? | Hai câu phân tích phía trên, hai đồ thị phía dưới. Cùng kỳ, thang riêng theo đơn vị | Trắng, chữ đậm, dự phóng có gạch chéo và F |
| Giá trị phụ thuộc biến nào? | Ma trận có ô cơ sở, thang màu và giới hạn mô hình sát hình | Thang tuần tự, tránh tô xanh đỏ cho xác suất chưa biết |

## Ví dụ chọn ảnh và KPI

- Lọc dầu dùng xanh dầu và đồng. Vẽ tàu → bể → tháp chưng cất → nhóm sản phẩm. Tách công suất thiết kế khỏi sản lượng. Chú thích rõ khi dùng proxy thay GRM.
- Giấy dùng xanh rừng và vàng kraft. Nối OCC, máy xeo, cuộn giấy, carton. Đặt hao hụt, giá bán và lãi góp trên cùng cơ sở tấn.
- Địa ốc dùng xanh đậm và vàng đất. Ghép ảnh theo dự án với lịch pháp lý, mở bán, bàn giao. Tách phối cảnh khỏi ảnh tiến độ. Lịch bàn giao có thể quan trọng hơn bản đồ.
- Ngân hàng dùng navy và xanh ngọc. Ưu tiên dòng vốn và chất lượng tài sản. Với ngân hàng bán lẻ, so sánh cơ cấu vay và chi phí tín dụng. Với ngân hàng thiên về doanh nghiệp, xem tập trung tín dụng nếu có dữ liệu.
- Điện dùng xanh nước và xanh lá. Phân biệt thủy điện theo lưu lượng với nhiệt điện theo chi phí nhiên liệu. Bản đồ cần tọa độ có nguồn.

Ưu tiên màu thương hiệu khi có quy chuẩn. Mỗi trang dùng một màu chính, một màu nhấn, thêm đỏ khi có rủi ro. Tránh nền xanh phủ trang và bóng thẻ đồng loạt. Nguồn và giới hạn mô hình phải đọc rõ.

## Đặt ảnh bằng GPT

Khi có công cụ tạo ảnh GPT, tạo riêng từng ảnh theo brief sau. Nếu thiếu công cụ, giữ brief và dùng ảnh đã có quyền sử dụng hoặc sơ đồ vector. Không gửi tài liệu nội bộ vào dịch vụ ngoài.

1. Ghi mục đích, chủ thể, giai đoạn, tỷ lệ, góc máy, vùng trống và ánh sáng. Bìa chừa 45% bên trái. Minh họa quy trình cần nền trắng, góc nhìn nhất quán, chừa chỗ đặt số.
2. Ví dụ cho trang quy trình BSR. “Wide technical editorial illustration, white background. One continuous left-to-right generic refinery process, offshore tanker, crude tanks, distillation towers, product storage and loading jetty. Consistent isometric view, navy steel and restrained copper accents. Separate silhouettes and space below for labels. No letters, labels, arrows, digits, logos or fabricated maps.”
3. Soát đúng loại thiết bị và thứ tự với tài liệu kỹ thuật. Vẽ mũi tên, chữ, KPI và chú thích bằng code. Ghi rõ ảnh AI minh họa, tránh dùng làm bằng chứng tiến độ hoặc địa hình thật.
4. Lưu nguồn, quyền sử dụng, prompt và trang sử dụng. Kiểm tra ảnh không lặp, không che nhãn và không mang thương hiệu ngoài phạm vi.

## Xuất bản

Mở [mẫu BSR](../../../examples/bsr-bao-cao-tu-dong/v6/). Dùng `templates/editorial.py` cho hai chuỗi cột có 2–7 kỳ. Nhập kỳ chưa công bố bằng null, forecast_start là vị trí tính từ 0, bằng số kỳ nếu toàn bộ là lịch sử. Chọn oil, paper, bank, power hoặc property. Kiểm tra độ dài tiêu đề, nhãn và đơn vị sau khi đổi dữ liệu vì mẫu dùng vị trí cố định. Tránh nhúng JPEG toàn trang trong SVG. Giữ chữ, trục và bảng dạng vector, chỉ ảnh là raster.
