# Hệ thiết kế rút từ mẫu DHC v10

Đúc kết bằng cách xem trực tiếp cả 38 trang render từ PDF gốc. Màu ghi dưới
đây là màu ước lượng từ trang đã render, không phải mã màu gốc trong file
thiết kế; khi dựng lại phải lấy mẫu từ file nguồn nếu có.

## 1. Khung báo cáo

- Khổ 16:9, 38 trang: bìa, hai trang tóm tắt, mục lục, mười ba chương nội
  dung, trang rủi ro và ngưỡng hành động, trang liên hệ và khuyến cáo.
- Hai trang tóm tắt tách hai lớp: trang đầu là thông tin cổ phiếu, khuyến
  nghị, dự phóng, luận điểm và yếu tố theo dõi; trang sau là nền ngành và
  triển vọng. Người đọc bận chỉ đọc hai trang này vẫn nắm được quyết định,
  bằng chứng chính và điều kiện làm quyết định sai.
- Mục lục hai cột cân nhau. Mỗi chương có số thứ tự, tên chương, một dòng mô
  tả viết như luận điểm rút gọn và khoảng trang căn phải. Dòng mô tả không
  nhắc lại tên chương mà nói chương đó chứng minh điều gì.
- Thứ tự chương là một chuỗi quyết định: giới thiệu doanh nghiệp, cổ đông và
  quản trị, hệ sinh thái, vị thế, chuỗi giá trị, vị thế ngành trong nước so
  với thế giới, cạnh tranh, triển vọng ngành, xu thế ngành, tài chính, triển
  vọng kinh doanh, luận điểm đầu tư, định giá và khuyến nghị, rủi ro.

## 2. Bìa

- Ảnh ngành chiếm khoảng nửa phải trang và hòa vào nền tối bằng gradient,
  không khung, không mép cắt cứng.
- Nửa trái là mảng màu đậm của ngành: logo đơn vị phát hành ở trên, nhãn loại
  báo cáo chữ hoa kèm gạch nhấn ngắn, tên doanh nghiệp rất lớn hai dòng,
  chip mã và sàn, tên ngành, rồi một câu luận điểm ngắn và một dòng hành
  động cụ thể.
- Bìa ít chữ nhưng đủ ba thứ: doanh nghiệp nào, ngành gì, nhà đầu tư nên làm
  gì. Không đưa bảng chỉ tiêu lên bìa.

## 3. Giải phẫu trang phân tích

Nhịp trang lặp lại có chủ đích để người đọc học một lần rồi đọc nhanh cả báo
cáo:

1. Đầu trang: biểu tượng tam giác nhỏ, tên chương chữ hoa đậm màu chính, dòng
   phụ nghiêng màu nhấn ngay dưới nói phạm vi trang, tên đơn vị phát hành nhỏ
   ở góc phải, đường kẻ mảnh khép khối đầu trang.
2. Tiêu đề kết luận đậm, một dòng, chứa hệ quả hoặc con số quyết định; không
   dùng tên chủ đề trơ.
3. Thân văn hai cột ở nửa trên: cột trái nêu khẳng định và bằng chứng, cột
   phải nêu cơ chế, mặt trái hoặc điều kiện. Số trong văn là số gánh lập
   luận, không chép lại toàn bộ nhãn biểu đồ.
4. Vùng bằng chứng ở nửa dưới: hai hoặc ba biểu đồ, bảng rút gọn, sơ đồ hoặc
   danh sách đánh số, mỗi vùng trả lời một mặt khác của cùng câu hỏi.
5. Dải khép trang khi cần: điều kiện sử dụng số, công thức, giới hạn của phép
   so sánh hoặc ngưỡng kiểm chứng, đặt trong nền nhạt hoặc sau vạch nhấn dọc.
6. Chân trang mảnh: nguồn và phạm vi số ở trái, tên bộ phận nghiên cứu và số
   trang ở phải. Phần này thuộc mẫu gốc; khi áp cho pipeline hiện hành phải
   đối chiếu quy tắc mặt báo cáo sạch ở file đối chiếu.

Khoảng trắng đáy trang được giữ đều. Biểu đồ không đóng khung; tách vùng bằng
khoảng trắng, tiêu đề biểu đồ và đường trục.

## 4. Màu và chữ

- Palette suy từ ngành giấy và bao bì: xanh ngọc đậm khoảng `#004D38` làm màu
  chính, vàng đồng khoảng `#C9A24D` làm màu nhấn và đối trọng, xanh lá sáng
  hơn cho chuỗi phụ, nền phụ xanh rất nhạt và vàng rất nhạt, chữ charcoal.
- Màu có vai trò ngữ nghĩa ổn định trong cả báo cáo: xanh đậm là doanh nghiệp
  hoặc kỳ được nhấn, vàng đồng là mốc so sánh, kịch bản hoặc dự phóng, đỏ chỉ
  cho số âm, rủi ro và ngưỡng bị chạm.
- Dự phóng và kịch bản phân biệt bằng gạch chéo chéo trên cột hoặc thanh;
  lịch sử để đặc. Quy ước này giữ ở mọi biểu đồ, kể cả ma trận và thanh ngang.
- Chữ sans-serif, tiêu đề và số chính đậm, thân văn thường, dòng phụ chương
  nghiêng màu nhấn. Số luôn kèm đơn vị và phạm vi kỳ ngay tại chỗ.
- Mật độ chữ của mẫu cao; đây là điểm không sao chép nguyên trạng. Khi dựng
  theo chuẩn hiện hành, giữ sàn nội dung 25 và heading 32 ở khổ hiển thị
  1920×1080, biên tập hoặc chia trang thay vì thu nhỏ chữ.

## 5. Ngữ pháp biểu đồ

- Cột phẳng, nhãn giá trị đặt trực tiếp trên đầu cột, trục bắt đầu từ 0, lưới
  ngang tối thiểu hoặc bỏ hẳn, đường trục mảnh.
- Tiêu đề biểu đồ đậm căn trái, dòng phụ nhỏ ghi đơn vị, kỳ và phạm vi; chú
  giải chỉ dùng khi nhãn trực tiếp không đủ.
- Thanh ngang cho tỷ trọng, độ nhạy và so sánh mốc; độ dài đúng tỷ lệ, số ở
  cuối thanh.
- Đường cho biên và giá theo thời gian, ghi nhãn điểm đầu, điểm ngoặt và điểm
  cuối thay vì mọi điểm.
- Bánh hoặc vòng chỉ cho cơ cấu sở hữu và cơ cấu thị trường, kèm bảng tỷ lệ
  bên cạnh để đọc số chính xác.
- Cầu nối và cột chồng dùng khi cần tách đóng góp; ghi rõ phần nào là hiệu ứng
  lượng, phần nào là hiệu ứng biên hoặc giá.
- Ma trận độ nhạy tô đậm ô cơ sở, các ô còn lại nhạt dần theo khoảng cách;
  ghi công thức và mốc so sánh ngay dưới ma trận.
- Mọi phép minh họa đều ghi giả định và giới hạn cạnh hình: số nào là minh
  họa, chưa gồm chi phí gì, điều kiện nào phải đủ mới được ghi nhận.

## 6. Các họ bố cục đáng học

- **Tóm tắt quyết định:** cột trái thông tin cổ phiếu và đồ thị giá, cột phải
  khuyến nghị, dự phóng, luận điểm đánh dấu đầu dòng và yếu tố theo dõi.
- **Giới thiệu:** đoạn văn, ảnh nhà máy một cột và timeline lịch sử chạy ngang
  đáy trang, mốc năm đậm, sự kiện một dòng.
- **Cơ cấu sở hữu:** bánh cơ cấu bên trái, biểu đồ mô phỏng thanh khoản bên
  phải; biến tỷ lệ sở hữu thành câu hỏi giao dịch được.
- **Sơ đồ tổ chức:** hộp công ty mẹ trên, công ty con và liên kết dưới, tỷ lệ
  sở hữu là số lớn nhất trong hộp, vai trò trong chuỗi ghi một dòng.
- **Chuỗi giá trị:** trang mạnh nhất của mẫu. Hai làn theo mảng kinh doanh,
  cột đọc theo chiều đầu vào, sản xuất, sản phẩm, đầu ra; mỗi nút có hình vật
  thể, công suất hoặc tỷ trọng, biên tham chiếu; cột phải là khác biệt mẫu số,
  cơ cấu nguyên liệu và nguyên nhân phải mua ngoài. Luồng nội bộ và bán ngoài
  phân biệt bằng tỷ lệ ghi tại đầu ra.
- **Timeline dự án hai cột:** trái là mốc triển khai theo thời gian, phải là
  mốc vận hành theo kịch bản; cùng một dự án đọc được cả lịch xây dựng lẫn
  lịch ghi nhận kết quả.
- **Bản đồ và xếp hạng:** bảng xếp hạng kèm cờ, bản đồ thế giới giản lược,
  vòng cơ cấu thị trường và số lớn thị phần; vị thế quốc gia đọc trong một
  trang.
- **Danh sách điều kiện đánh số:** vòng số màu chính, tiêu đề điều kiện đậm,
  giải thích một dòng; dùng cho điều kiện sử dụng số, tiêu chí so sánh và
  điều kiện ghi nhận lợi ích.
- **Luận điểm từng trang:** mỗi luận điểm một trang riêng, tiêu đề đánh số
  luận điểm, bằng chứng định lượng và điều kiện để luận điểm đứng vững.
- **Định giá bằng công thức nhìn thấy được:** hộp biến số nhân với hệ số ra
  giá trị, bên cạnh là kiểm chứng chéo bằng phương pháp khác và vùng hành
  động; người đọc tự thay biến được.
- **Rủi ro thành ngưỡng hành động:** thẻ ngưỡng số lớn ở trên, thang hành
  động theo vùng giá ở dưới, câu chốt: chạm bất kỳ ngưỡng nào thì cập nhật
  lại biến nào trước khi tiếp tục.

## 7. Cách viết

- Luận điểm viết dứt khoát, có động từ hành động và điều kiện đi kèm; rủi ro
  để chương riêng, không pha loãng từng câu luận điểm.
- Mỗi khẳng định lớn đi kèm cơ chế: vì sao quy mô, tự chủ nguyên liệu hay vị
  trí địa lý biến thành biên, dòng tiền hoặc định giá.
- Số lớn luôn có mốc so sánh cùng phạm vi: đối thủ cùng loại công suất, kỳ
  trước cùng độ dài, hoặc ngưỡng hòa vốn.
- Chỗ số dễ bị hiểu sai được chặn ngay tại trang: mẫu số khác nhau, công suất
  danh định chưa chứng minh hiệu quả, lợi ích chưa được cộng trùng, kịch bản
  không gắn xác suất.
- Thuật ngữ trên mặt báo cáo ưu tiên tiếng Việt; chỉ giữ tên riêng và viết tắt
  phổ biến.

## 8. Kiểm tra trước khi xuất theo mẫu này

- Đọc bìa và hai trang tóm tắt: có biết quyết định, lý do và điều kiện sai
  trong ba phút không.
- Đọc riêng các tiêu đề kết luận theo thứ tự: có thành một lập luận liền mạch
  không.
- Mỗi trang phân tích có tối thiểu hai vùng bằng chứng độc lập và một cơ chế
  giải thích, không chỉ hai biểu đồ cùng dữ liệu.
- Màu, gạch chéo dự phóng và vai trò của đỏ nhất quán từ trang đầu tới cuối.
- Mọi số minh họa ghi giả định; mọi so sánh ghi phạm vi; mọi kịch bản ghi mốc
  vận hành tương ứng.
- Trang rủi ro trả lời được: ngưỡng nào chạm thì làm gì, cập nhật biến nào.
