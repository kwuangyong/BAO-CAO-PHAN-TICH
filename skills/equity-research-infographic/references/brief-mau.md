# Mẫu brief: báo cáo, từng trang, và ảnh

Giao brief theo cụm nhiều trang liên tục thì nhịp giữa các slide kề nhau dễ giữ
hơn giao từng trang rời. Nếu brief thiếu thứ quyết định bố cục, agent hỏi một
lần kèm đề xuất. Còn lại tự quyết và làm luôn.

## 1. Brief mở đầu một báo cáo

Agent tự dựng Sector Profile từ `sector-profiles.md`; người dùng chỉ cần cho
những gì agent không tự suy ra được.

```
Doanh nghiệp / mã / sàn:
Ngành và phân khúc thật (không phải ngành trên giấy đăng ký):
Loại tài liệu: doanh nghiệp chuyên sâu / cập nhật quý / ngành / outlook vĩ mô
Luận điểm và khuyến nghị (hoặc: chưa chốt, trình bày bằng chứng)
Mô hình và file số: [đường dẫn] — thuộc bản báo cáo nào
Slide master / thương hiệu / khổ trang:
Báo cáo tham khảo phong cách, nếu có: [file] — tham khảo màu và giọng,
  không phải khuôn bố cục
Cách tài liệu sẽ được đọc: in và đọc kỹ / gửi email / trình bày
Điều cấm trình bày, dữ liệu biết chắc là thiếu:
```

Từ brief này agent trả lại ba thứ trước khi vẽ: Sector Profile cụ thể hóa,
Slide Plan (mỗi trang một câu hỏi và một loại A–M), Visual Design Plan
(palette kèm bộ bề mặt, hệ ảnh, nhịp mật độ, chỗ cố ý phá mặc định, và bản đồ
bề mặt từng trang: nền, bề mặt neo, dạng chart hoặc bảng, lý do nếu trang cố
ý giữ trắng).

## 2. Brief từng trang

Hai dòng đầu quyết định gần như toàn bộ cách trình bày, nên đừng bỏ chúng.

```
[PHẦN]. [SỐ]. [TÊN MỤC]  — thuộc bản báo cáo nào, file nào
Loại slide: A bìa / B tóm tắt / C tổng quan / D lịch sử / E cơ cấu /
            F cổ đông / G chuỗi giá trị / H phân tích / I ngành / J dự án /
            K tài chính / L định giá / M rủi ro / phụ (mục lục, phân chương...)
Câu hỏi slide trả lời: ...
Tiêu đề kết luận: ... (có con số hoặc hệ quả)
Bằng chứng: đồ thị/bảng/sơ đồ cần dựng, trục, đơn vị, mốc tham chiếu
  (trang H: hai vùng bằng chứng, mỗi vùng một mặt khác nhau;
   ghi tỷ lệ chia nếu đã biết trọng lượng, không thì agent tự quyết)
Cơ chế và hàm ý cần nói: ...
Số liệu chính xác (nguyên văn mô hình, kèm năm và phạm vi)
Điều cấm trình bày, nếu có
Ảnh/asset sẵn có, nếu có
Trang trước để lại câu hỏi gì, trang này mở câu hỏi gì:
```

Hai trường agent tự điền từ bản đồ bề mặt, người dùng không phải ghi, nhưng
trang chưa sẵn sàng để vẽ nếu chúng trống: **bề mặt của trang** (nền gì, panel
nào gánh bằng chứng, bề mặt neo là gì) và **dạng hình kèm điểm nhấn màu**
(chart nào, kỳ hoặc chuỗi nào được nhấn, mốc tham chiếu nào có mặt; hoặc bảng
vì sao thắng chart ở trang này).

Agent tự trả lời tám câu hỏi thiết kế trong SKILL.md mục 3 từ brief này. Người
dùng không phải điền cả tám; họ chỉ cần không để trống câu hỏi của trang và số
liệu chính xác.

## 3. Visual Brief cho ảnh lớn

Mẫu đầy đủ và kỹ thuật hòa bìa nằm ở `visual-brief-va-bia.md`. Rút gọn, mỗi
ảnh lớn cần: mục đích, ngành, đối tượng và trạng thái thật, góc máy, phong
cách, bảng màu, ánh sáng, tỷ lệ, vị trí đặt chữ, liên hệ nội dung. Bìa ghi
thêm kỹ thuật hòa ảnh sẽ dùng (full-bleed + scrim, masking tan một phía, hay
editorial split) và vùng chữ an toàn nằm ở đâu.

## Ví dụ (số giả định, không phải doanh nghiệp thật)

```
V.5. Điểm hòa vốn dự án X — deck chính, trang 27
Loại slide: H phân tích, chia 60:40
Câu hỏi: dự án cần chạy bao nhiêu công suất mới hòa vốn, và mốc đó nhạy thế nào với giá bán?
Tiêu đề: "Hòa vốn EBIT ở 41% công suất, nhưng giá bán giảm 5% đẩy mốc lên 47%"
Bằng chứng 1 (mức độ, 60%): đường lãi góp cắt chi phí cố định, trục 0-400 nghìn tấn.
Bằng chứng 2 (độ nhạy, 40%): mốc hòa vốn theo ba mức giá bán.
Cơ chế: chi phí cố định lớn nên đòn bẩy vận hành cao; hàm ý: năm đầu tăng tải
  quyết định phần lớn chênh lệch lợi nhuận giữa các kịch bản.
Lãi góp cơ sở 1,70 triệu đồng/tấn (mô hình). Chi phí cố định 270 tỷ/năm.
Cấm: không gọi lãi góp là biên gộp; không nội suy năm 2029F (chưa có Excel).
```

```
I.2. Lịch sử hình thành — deck chính, trang 6
Loại slide: D lịch sử, timeline phân tầng ba giai đoạn
Câu hỏi: mốc nào đổi quỹ đạo doanh nghiệp?
Mốc: 2003 thành lập / 2011 nhà máy 2 / 2017 niêm yết / 2024 khởi công dự án X.
Trục theo năm thật, mỗi mốc kèm ý nghĩa, ảnh cơ sở tại mốc 2011 và 2024.
Cấm bịa thành tích chưa có tài liệu.
```

```
Bìa — deck chính
Loại slide: A bìa, full-bleed + scrim về phía trái
Ảnh: sản phẩm tiền cảnh lớn ở phải, nhà xưởng lùi về sau, một phần ba trái
  yên và tối để đặt chữ. Ánh sáng ấm, màu nền lấy từ vùng tối của ảnh.
Chữ: logo, loại tài liệu, tên doanh nghiệp, mã/sàn, một câu luận điểm, ngày.
Cấm: khung ảnh dán nền, mép cắt cứng, cụm KPI, bảng.
```
