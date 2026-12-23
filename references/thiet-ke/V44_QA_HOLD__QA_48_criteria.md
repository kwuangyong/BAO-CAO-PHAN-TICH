# QA_48_criteria.csv

| id | group | criterion | status | evidence |
| --- | --- | --- | --- | --- |
| V01 | Kỹ thuật | PPTX đọc được | PASS | Đọc PPTX thành công |
| V02 | Kỹ thuật | CRC PPTX | PASS | CRC PPTX/POTX |
| V03 | Kỹ thuật | Số trang PPTX | PASS | 40 slide |
| V04 | Kỹ thuật | Tỷ lệ 16:9 | PASS | 16:9 |
| V05 | Kỹ thuật | PDF đủ trang | PASS | 40 trang PDF kết xuất mới |
| V06 | Kỹ thuật | Ảnh đủ trang | PASS | 40 ảnh kết xuất mới |
| V07 | Kỹ thuật | Ảnh Full HD | PASS | Kiểm tra kích thước tất cả ảnh |
| V08 | Kỹ thuật | CRC ZIP ảnh | PASS | CRC ZIP ảnh |
| V09 | Nội dung | Biểu đồ khớp cache nguồn | PASS | 18/18 cache biểu đồ khớp nguồn |
| V10 | Nội dung | Bảng gốc khớp từng ô | PASS | 2/2 bảng gốc khớp từng ô |
| V11 | Nội dung | Văn bản gốc khớp sau chuẩn hóa | PASS | 0 chuỗi văn bản gốc thiếu ở cấp đối tượng |
| V12 | Nội dung | Kỳ FDI | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: Giữ kỳ FDI 10/11 tháng, không tự sửa |
| V13 | Nội dung | Chênh lệch vàng | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: Giữ 1,29 triệu đồng, phép trừ hiển thị 1,30 |
| V14 | Nội dung | Kiểm chứng số trong infographic | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: Chưa kiểm chứng độc lập các số liệu trong ảnh |
| V15 | Nội dung | Bảo toàn câu chữ infographic | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: 18 ảnh nguồn khớp SHA-256; trang 34 phiên âm trực tiếp; chưa đối chiếu độc lập |
| V16 | Nội dung | Miễn trừ trách nhiệm | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: So khớp văn bản cấp đối tượng trang 40 |
| V17 | Nhận diện | Màu đỏ chủ đạo | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: 18 infographic nguồn vẫn màu xanh/vàng; 19 bản chỉnh sửa riêng dùng đỏ/trắng/xám |
| V18 | Nhận diện | Font Times New Roman | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V19 | Nhận diện | Font Arial cho dữ liệu | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V20 | Nhận diện | Header thống nhất | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V21 | Nhận diện | Footer thống nhất | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V22 | Nhận diện | Logo chính thức | PENDING | Kế thừa, chưa tái kiểm định toàn bộ: Chưa xác minh logo chính thức |
| V23 | Nhận diện | Nền bìa chính thức | PENDING | Kế thừa, chưa tái kiểm định toàn bộ: Chưa có nền bìa chính thức |
| V24 | Nhận diện | Đối chiếu 3 MASTER gốc | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: Thiếu 3 tài liệu MASTER |
| V25 | Bố cục | Đối tượng vượt biên cấp slide | PASS | 0 đối tượng vượt biên |
| V26 | Bố cục | Lưới 12 cột | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V27 | Bố cục | Khoảng cách tiêu đề | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V28 | Bố cục | Khoảng trắng | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V29 | Bố cục | Tràn chữ | PARTIAL | Đã xem 3 ảnh ứng viên sửa mới; còn sát dòng tại nhóm ngành trang 09; chưa kiểm định chi tiết 40 trang. |
| V30 | Bố cục | Chồng lấn chữ | PARTIAL | Đã xem 3 ảnh ứng viên sửa mới; còn sát dòng tại nhóm ngành trang 09; chưa kiểm định chi tiết 40 trang. |
| V31 | Bố cục | Tương phản chữ | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V32 | Bố cục | Cỡ chữ tối thiểu | HOLD | Cả ba ứng viên còn dưới 11 pt; không tích hợp. |
| V33 | Dữ liệu trực quan | Infographic native | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: 1/19 tái dựng trong bản 40 trang; 18 ứng viên giữ ngoài bản tích hợp |
| V34 | Dữ liệu trực quan | Biểu đồ vàng không nội suy | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Trang 35 bản chính dùng ảnh nguồn; ứng viên giữ đồ thị raster |
| V35 | Dữ liệu trực quan | Nhãn trục đọc được | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V36 | Dữ liệu trực quan | Chú giải biểu đồ | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V37 | Dữ liệu trực quan | Đơn vị dữ liệu | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V38 | Dữ liệu trực quan | Ý nghĩa màu trong ảnh | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: 18/18 ảnh nguồn giữ nguyên mã băm; trang 34 giữ phân loại kỳ hạn 12 tháng bằng nền đỏ nhạt |
| V39 | Dữ liệu trực quan | Bảng so sánh mới | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V40 | Dữ liệu trực quan | Workbook Excel biểu đồ | PENDING | Kế thừa, chưa tái kiểm định toàn bộ: Chưa khôi phục workbook gốc |
| V41 | Nghiệm thu | Bìa nâng cấp toàn diện | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: Bìa kế thừa, chưa nâng cấp |
| V42 | Nghiệm thu | Phân chương | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Rà soát tổng quan V4.2; chưa kiểm chứng toàn bộ đối tượng/nguồn |
| V43 | Nghiệm thu | 5 prototype | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: Chưa nghiệm thu lại 5 prototype |
| V44 | Nghiệm thu | Kiểm tra tổng quan 40 trang | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Đã xem bốn contact sheet của bản 40 trang |
| V45 | Nghiệm thu | Kiểm tra trực quan chi tiết 40 trang | PARTIAL | Kế thừa, chưa tái kiểm định toàn bộ: Đã xem trang 34 riêng Full HD, còn lại tổng quan |
| V46 | Nghiệm thu | Microsoft PowerPoint | PENDING | Kế thừa, chưa tái kiểm định toàn bộ: Chỉ kết xuất LibreOffice |
| V47 | Nghiệm thu | Quyền tài nguyên ảnh | PENDING | Kế thừa, chưa tái kiểm định toàn bộ: Chưa xác minh quyền tài nguyên |
| V48 | Nghiệm thu | Sẵn sàng phát hành | HOLD | Kế thừa, chưa tái kiểm định toàn bộ: Không đủ điều kiện phát hành |
