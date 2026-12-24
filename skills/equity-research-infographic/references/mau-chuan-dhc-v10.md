# Mẫu chuẩn DHC v10 của giám đốc khối — bản rút gọn cho skill

Nguồn: bản PDF 38 trang khổ 16:9 người dùng cung cấp và xác nhận là mẫu chuẩn
của giám đốc khối phòng ngày 24/12/2026. Gói đầy đủ ở
`examples/dhc-mau-chuan-giam-doc/` gồm hệ thiết kế, bản đồ 38 trang và đối
chiếu chuẩn hiện hành. File này chỉ giữ phần áp dụng khi dựng báo cáo.

## Thứ tự ưu tiên người dùng chốt 24/12/2026

Lấy kiến trúc quyết định của giám đốc khối trước, rồi mới đến chuẩn của người
dùng. Kiến trúc của giám đốc gánh cấu trúc và thứ tự đọc của báo cáo; chuẩn
của người dùng gánh cách sản xuất và kiểm chứng gồm sàn chữ 25/32, mặt báo
cáo sạch kèm truy vết nội bộ, palette theo ngành, thuật ngữ tiếng Việt, hình
trực quan xuyên suốt, mô hình Excel sống, hồi quy khóa giả định và lớp chữ
search/copy được. Khuyến nghị, giá mục tiêu và vùng hành động chỉ trình bày
kiểu mẫu này khi brief hoặc mô hình đã chốt con số; không tự sinh giá mục
tiêu để lấp bìa.

## Kiến trúc lập luận bảy lớp

1. Quyết định là gì: bìa và hai trang tóm tắt nêu luận điểm, hành động, dự
   phóng, yếu tố theo dõi và nền ngành.
2. Doanh nghiệp là ai và mạnh ở đâu: giới thiệu, cổ đông, hệ sinh thái, vị
   thế quy mô và hiệu quả so với nhóm so sánh.
3. Cỗ máy vận hành kiếm tiền bằng cơ chế nào: chuỗi giá trị theo luồng đầu
   vào, sản xuất, sản phẩm, đầu ra; định mức, độ nhạy chi phí, công suất,
   tự chủ nguyên liệu, cấu trúc vốn dự án.
4. Thị trường có đủ chỗ không: vị thế ngành trong nước so với thế giới, cầu
   lõi, cạnh tranh, lợi thế điểm giao hàng, cung cầu và xu thế nguồn cung.
5. Tiền đã về thế nào và dự phóng dựa trên gì: chu kỳ lợi nhuận, dòng tiền,
   dự phóng, tăng tải hấp thụ chi phí cố định.
6. Vì sao giá chưa phản ánh hết: mỗi luận điểm một trang, định giá bằng công
   thức nhìn thấy được, kiểm chứng chéo, ma trận độ nhạy, kịch bản theo mốc
   vận hành không gắn xác suất.
7. Khi nào phải đổi ý: thẻ ngưỡng rủi ro gắn với thang hành động và biến phải
   cập nhật trước khi tiếp tục.

## Nhịp trang

- Đầu trang: tên chương chữ hoa màu chính, dòng phụ nghiêng màu nhấn, tên đơn
  vị phát hành góc phải, kẻ mảnh.
- Tiêu đề kết luận một dòng chứa hệ quả hoặc số quyết định.
- Thân văn hai cột: khẳng định và bằng chứng ở trái, cơ chế và điều kiện ở
  phải.
- Hai đến ba vùng bằng chứng độc lập ở dưới; biểu đồ không đóng khung, nhãn
  số trực tiếp, trục từ 0, lưới tối thiểu.
- Dải khép trang ghi điều kiện sử dụng số, công thức hoặc giới hạn so sánh.
- Mục lục hai cột cân nhau, mô tả chương viết như luận điểm rút gọn, khoảng
  trang căn phải.

## Màu và quy ước

- Palette suy từ ngành; trong mẫu là xanh ngọc đậm và vàng đồng của ngành
  giấy. Màu chính cho doanh nghiệp và kỳ nhấn, màu nhấn cho mốc so sánh và
  kịch bản, đỏ chỉ cho âm và rủi ro.
- Dự phóng và kịch bản gạch chéo, lịch sử để đặc, giữ quy ước ở mọi hình.
- Số lớn luôn có mốc so sánh cùng phạm vi; số minh họa luôn ghi giả định và
  giới hạn; chỗ dễ cộng trùng hoặc khác mẫu số phải chặn ngay tại trang.

## Giới hạn áp dụng

- Không sao chép cỡ chữ nhỏ của mẫu: giữ sàn nội dung 25, heading 32 ở khổ
  1920×1080.
- Không sao chép dòng nguồn chân trang khi brief theo chuẩn mặt báo cáo sạch;
  truy vết giữ ở repo, mô hình và ghi chú nội bộ.
- Không tự đặt giá mục tiêu, vùng mua hay xác suất kịch bản vì mẫu có khuyến
  nghị phát hành; chỉ học cách trình bày khi brief đã chốt các con số đó.
- Không áp palette, mười ba chương hay số liệu DHC cho mã khác; đổi chương
  theo mô hình kinh doanh của ngành, giữ kiến trúc bảy lớp.
