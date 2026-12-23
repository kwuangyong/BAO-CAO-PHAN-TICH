# Hệ thiết kế ASEAN VIP xanh–vàng

Đây là đặc tả mặc định cho slide ảnh nghiên cứu dạng editorial, không phải mẫu nội dung cố định. Khi có ảnh/master mới được người dùng chọn, ưu tiên yêu cầu đó; giữ phần thông tin hiện hành.

## 1. Hình thức và phân cấp

| Thành phần | Mặc định |
|---|---|
| Canvas | 16:9, PNG mục tiêu 3840×2160; thiết kế theo hệ tọa độ 1920×1080 rồi nhân 2 khi render |
| Nền | Trắng #FFFFFF, thoáng, độ tương phản cao |
| Xanh tiêu đề | #014012; xanh dữ liệu chính #075225 hoặc #00602A |
| Vàng nhấn | #BC9C22, vàng nhẹ #F9DF78; dùng có mục đích, ưu tiên dữ liệu dự phóng/đối chiếu |
| Chữ và lưới | #222222, #E6EAE7; xám phụ có tương phản đọc được |
| Typography | Sans-serif chuyên nghiệp hỗ trợ tiếng Việt đầy đủ, một họ font nhất quán; chọn font gần nhất sẵn có nếu nguồn không cung cấp |
| Header | Nhãn chương/mã ngắn ở trên, đường xanh mảnh; logo thật ở góc phải khi có tài sản logo gốc được phép dùng. Không bịa logo hoặc tạo logo méo |
| Tiêu đề | Dẫn dắt bằng kết luận, xanh đậm, 30–40 px tại 1920; một dòng nếu có thể |
| Thân văn | 23–26 px, chiều dài dòng hợp lý, 1–2 đoạn khoảng 100–160 từ khi có đủ chứng cứ; không ép đủ chữ |
| Đồ thị | Tiêu đề ngắn, chữ xanh đậm, nhãn 18–21 px; đơn vị gắn với tiêu đề/trục; màu nhất quán |
| Footer | Nguồn, kỳ hoặc ngày chốt, số trang theo tài liệu; 15–18 px; đường kẻ xanh mảnh |
| Lưới | 12 cột; lề ngang 55–70 px ở 1920, hai đồ thị 6/6 hoặc 7/5; gutter đủ tách hai vùng |
| Phân bổ | Phần trên 35–43% vùng nội dung, phần dưới 50–58% cho hai đồ thị; dành không gian header, tiêu đề, footer riêng |

Các mã màu và cỡ chữ là tham chiếu thiết kế, không bắt buộc tuyệt đối nếu làm mất khả năng đọc. Tỷ lệ chữ giữ tương đương ở 4K. Canh lề, baseline, bề rộng, khoảng cách và vị trí nguồn đồng nhất. Khi không đủ chỗ, rút câu hoặc bỏ nội dung lặp thay vì ép chữ nhỏ.

**Không dùng mặc định:** badge, pill, KPI card, thẻ nổi, banner bo tròn, icon trang trí, hình nền sặc sỡ, viền/nền hộp phân chia đoạn văn, đổ bóng, 3D, đồ thị kiểu dashboard, gradient trang trí, câu sáo rỗng, chữ nghệ thuật, watermark của theme, ảnh minh họa không liên quan. Dùng đường và nhấn màu tinh tế khi chúng giúp đọc dữ liệu.

## 2. Chọn đồ thị theo câu hỏi phân tích

| Chủ đề | Đồ thị 1 | Đồ thị 2 khả dụng |
|---|---|---|
| Tổng quan | Quy mô/doanh thu theo năm | Lợi nhuận hoặc cơ cấu kinh doanh |
| Cổ đông | Thanh ngang xếp theo tỷ lệ hoặc biểu đồ 100% với nhãn trực tiếp | Thay đổi tỷ lệ theo các mốc đã xác minh, hoặc số cổ phần/sự kiện quyền nếu có thật; không dựng cơ cấu giả |
| Công ty con/liên kết | Sơ đồ sở hữu với tỷ lệ có nguồn, phân cấp đúng | So sánh quy mô/năng lực từng pháp nhân nếu có dữ liệu; nếu thiếu chỉ dùng sơ đồ |
| Chuỗi giá trị | Sơ đồ dòng vật chất, định lượng điểm nút nếu có | Kinh tế đơn vị, cơ cấu nguyên vật liệu hoặc sản lượng |
| Đầu vào | Giá nguyên liệu hoặc cơ cấu nguồn cung | Chênh lệch giá bán–đầu vào, định mức hoặc độ nhạy chi phí |
| Sản xuất | Công suất và sản lượng (đơn vị đồng nhất) | Hiệu suất, giá thành trên đơn vị, biên lợi nhuận hoặc tỷ lệ vận hành |
| Đầu ra | Sản lượng/nhu cầu theo thị trường hoặc nhóm khách hàng | ASP, cơ cấu thị trường thực tế, chỉ số cầu có nguồn |
| Vị thế ngành | So sánh công suất/thị phần/chi phí cùng định nghĩa | Xu hướng cung–cầu, giá hoặc tăng trưởng |
| Tài chính | Doanh thu/LNST hoặc EBIT theo kỳ | Biên lợi nhuận, CFO, FCFF, nợ/khả năng trả nợ |
| Triển vọng | Sản lượng/doanh thu lịch sử và dự phóng | Lợi nhuận/biên/dòng tiền theo đúng giả định mô hình |
| Dự án đầu tư | Công suất hoặc CAPEX lũy kế theo mốc | Dòng tiền dự án/NPV/độ nhạy theo giả định đã khóa |
| Định giá | Cầu nối giá trị hoặc so sánh kỳ/kịch bản | Độ nhạy phù hợp, giá và giá trị trên cùng cơ sở, hoặc phân phối đã tính |
| Rủi ro | Biến rủi ro hoặc mức phơi nhiễm định lượng | Stress test minh bạch hoặc chỉ báo theo dõi có nguồn |

Không ép dữ liệu vào bảng nếu một chủ đề không có đủ chỉ tiêu. Đồ thị phải bổ trợ, không vẽ hai lần một chuỗi. Khi nguồn chỉ có một mốc, hạn chế mọi diễn giải xu thế.

## 3. Quy tắc dữ liệu thị giác

- Ưu tiên thanh/cột, đường, cột chồng khi các thành phần thật sự cộng được, waterfall nếu cộng trừ khớp, heatmap độ nhạy tính từ mô hình, hoặc bảng gọn. Không tạo biểu đồ vòng chỉ để trang trí.
- Dùng cột có gốc 0; giá trị âm xuống dưới. Với đường, đặt trục có tỷ lệ minh bạch. Tránh trục kép gây nhầm; nếu buộc dùng, gắn rõ từng trục và đơn vị. Tỷ lệ và chiều cao hình học phải khớp giá trị.
- Thực tế dùng xanh đậm; dự phóng dùng vàng hoặc nét đứt, ký hiệu A/F và legend rõ, không chỉ dựa vào màu; không nối chỉ số lũy kế 9T như năm đủ. Dùng năm đầu/cuối đúng nguồn.
- Dùng cùng cơ sở tiền tệ, đơn vị, kỳ, quy mô và kiểu làm tròn trong toàn đồ thị. Dùng quy ước tiếng Việt nhất quán (1.000,0; 12,5%; tỷ đồng; nghìn tấn). Tránh chữ quá nhỏ hoặc lặp tất cả giá trị nếu đồ thị chữ chồng.
- Snapshot cổ đông: ngày chốt cụ thể, tổng tỷ lệ kiểm 100%, phân biệt trực tiếp/gián tiếp, pháp nhân/cá nhân, cổ đông khác và free float; không dùng chung mốc nếu nguồn khác ngày. Nếu có thay đổi số cổ phần do quyền, không tự quy kết tỷ lệ sở hữu thay đổi.
- Sơ đồ công ty: phân biệt sở hữu trực tiếp, gián tiếp, quyền biểu quyết, công ty con/liên kết theo BCTC; không suy ra quan hệ khi thiếu dữ liệu.
- Số liệu thiếu: không nội suy, không kéo dài đường, không vẽ giá trị 0 giả. Đánh dấu dữ liệu chưa công bố khi cần; thay đồ thị bằng bảng hoặc sơ đồ có căn cứ.
- Trích nguồn ngay dưới đồ thị hoặc footer. Không dùng nguồn CTCK khác mặc định khi người dùng ưu tiên nguồn sơ cấp; nguồn mô hình phải ghi là dự phóng/giả định.
- Kiểm định ảnh cuối với bảng khóa, chứ không chỉ với prompt, bao gồm cả dữ liệu phụ, dấu âm, %/điểm %, đơn vị và năm.

## 4. Mật độ và phong cách viết

Mỗi trang chỉ có một kết luận trọng tâm. Viết hai đoạn khi đủ chứng cứ: đoạn đầu phân tích kết quả và cơ chế; đoạn hai phân tích điều kiện, giới hạn và chỉ báo theo dõi. Có thể một đoạn nếu chủ đề đơn giản. Triển vọng ưu tiên horizon theo yêu cầu, không bê lại mô tả hiện tại. Tự nhiên, trung lập, không thêm lời khen, không đánh giá quá mức độ chắc chắn. Tiêu đề không quá dài, tránh các nhãn “Insight”, “Hàm ý”, “Điểm nhấn” riêng biệt.
