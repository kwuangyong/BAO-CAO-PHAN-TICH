# Mẫu sản xuất và kiểm định ảnh slide

Dùng mẫu có biến dưới đây để tạo prompt cụ thể cho từng trang; thay hết placeholder bằng nội dung đã khóa trong phiên hiện hành. Không sao chép dữ liệu của một báo cáo khác hoặc in phần chỉ dẫn này lên ảnh.

## 1. Hợp đồng nội dung trang (không in)

- Tài liệu/phiên bản: [bản đang được sử dụng]
- Mã/chủ đề/trang: [mã], [chủ đề], [số trang hoặc để trống]
- Chế độ: [giữ nguyên dữ liệu / cập nhật có kiểm nguồn / tạo mới]
- Ngày chốt dữ liệu: [ngày rõ]
- Kết luận phải giữ: [nội dung nếu có]
- Nội dung khóa: [số liệu, kỳ, đơn vị, A/F, điều kiện, nguồn]
- Ngoại lệ/giới hạn: [không biết, không công bố, proxy đã được cho phép]
- Đồ thị 1 và 2: [dữ liệu điểm, đơn vị, trục, kiểu, nhãn, màu, nguồn]
- Nguồn footer: [tài liệu/kỳ hoặc ngày thực, đủ để xác định]

Nếu một chỉ tiêu không xác minh được, không đưa nó vào hợp đồng như một giá trị thực tế. Nếu người dùng chỉ muốn làm lại bố cục, không sử dụng nguồn mới để thay số trừ khi họ yêu cầu; báo bất nhất riêng.

## 2. Prompt cho ảnh

> Tạo đúng **một ảnh slide** 16:9 theo phong cách ASEAN VIP Premium Institutional Research Editorial, nền trắng #FFFFFF, xanh rừng #014012, vàng đồng #BC9C22, màu xám lưới nhẹ. Mục tiêu 3840×2160, rõ chữ tiếng Việt. Không badge, thẻ, ô màu, icon trang trí, illustration, hiệu ứng 3D hay trang trí không có chức năng. Thiết kế theo lưới và tỷ lệ trong design-and-chart-system.md. Header ngắn, logo thật nếu có, đường xanh mảnh, tiêu đề nêu kết luận. Phần trên là 1–2 đoạn văn phân tích tự nhiên ở dạng editorial, không in nhãn Insight/Hàm ý. Phần dưới hai đồ thị định lượng rộng, song song, cùng hàng hoặc 7/5, có tiêu đề, đơn vị, nhãn và nguồn. Nếu dữ liệu không đủ, dùng đúng đồ thị/bảng/sơ đồ đã chỉ định; không tự thêm đồ thị. Giữ chính xác toàn bộ text, số liệu, dấu âm, kỳ A/F, mốc, điều kiện và nguồn khóa dưới đây. Không tự phát minh chữ, số, tên, logo, kỳ hoặc kết luận. Không in prompt, ghi chú sản xuất, trường truy vết hay placeholder. Footer phẳng, đủ nguồn, số trang đúng nếu có.
>
> NỘI DUNG HIỂN THỊ:
> [Header chính xác]
> [Tiêu đề chính xác]
> [Đoạn phân tích chính xác]
> [Đồ thị 1 – danh sách giá trị, kỳ, đơn vị, nhãn, màu, trục]
> [Đồ thị 2 – danh sách tương ứng]
> [Nguồn và số trang chính xác]

Chỉ đưa nội dung đã kiểm chứng vào prompt. Nếu sửa ảnh do người dùng cung cấp, truyền ảnh tham chiếu phù hợp và chỉ định rõ thay đổi nào, thành phần nào giữ nguyên. Không dựng lại ảnh khác bằng phép trộn nhiều bản dữ liệu.

## 3. Kiểm tra và sửa

- Soát từng số, ký hiệu, dấu và đơn vị trên **ảnh render** với bảng khóa; kiểm tổng, phép tính, thứ tự, nhãn, tách kỳ, trục và đồ thị.
- Soát chữ tiếng Việt, font, khoảng trống, tiêu đề, lề, header/footer, tràn chữ, độ sắc nét.
- Kiểm đủ điều kiện và nguồn; không bị mất phần quan trọng do rút ngắn.
- Nếu ảnh gen sai ký tự hoặc số, sửa đúng chi tiết bằng công cụ ảnh; nếu vẫn không đảm bảo, dựng bản định lượng bằng công cụ trình chiếu/render có kiểm soát. Không sửa số bằng cách đoán. Không tuyên bố đã nghiệm thu khi chưa kiểm.
- Kiểm kích thước ảnh thực tế, giữ đúng 16:9; ghi rõ nếu upscale. Đặt tên tệp nhất quán, ví dụ [ticker]_Slide_[NN]_Editorial.png, thêm _4K chỉ khi thực sự đạt kích thước 3840×2160.
- Cho batch, lập danh sách trang/tiêu đề/nguồn, xử lý từng ảnh (không contact sheet thay cho ảnh), checkpoint sau từng trang, soát trật tự và đồng nhất. Không thay số trang, logic kết luận hay mất nội dung đã khóa. Nếu người dùng yêu cầu PDF/PPTX, kết xuất đúng số trang; giữ text/chart chỉnh sửa được khi phù hợp, hoặc chèn đúng ảnh toàn trang khi họ yêu cầu tổng hợp ảnh. Mở lại file cuối để xác minh.
