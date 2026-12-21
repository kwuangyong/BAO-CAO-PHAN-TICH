# Design QA và Financial QA

Chạy cho từng slide trước khi xuất, rồi chạy phần cả deck bằng contact sheet.
Chưa đạt thì tự chỉnh và render lại; không bàn giao trang chưa đạt kèm lời giải
thích. Câu hỏi nào trả lời "không" cũng phải sửa được bằng một hành động cụ thể
— nếu bạn không nói được sửa thế nào, bạn chưa hiểu lỗi.

## Mười một câu hỏi QA cho mỗi slide

1. **Đúng loại trực quan hóa chưa?** Hình có đi theo cấu trúc dữ liệu không:
   org chart cho cơ cấu, timeline cho lịch sử, sơ đồ luồng cho mô hình kinh
   doanh, waterfall cho cầu nối, football field cho khoảng giá trị? Cột có đang
   trả lời một câu hỏi mà đường, bản đồ hay sơ đồ trả lời tốt hơn không?
2. **Luận điểm rõ chưa?** Chỉ đọc tiêu đề, người đọc có mang theo được điều
   đúng không? Tiêu đề là kết luận hay tên chủ đề?
3. **Biểu đồ có hỗ trợ luận điểm không?** Bỏ biểu đồ đi, luận điểm có yếu đi
   thật không? Hai vùng bằng chứng có trả lời hai mặt khác nhau, hay vùng thứ
   hai vẽ lại vùng thứ nhất?
4. **Ảnh có liên quan ngành và trang này không?** Ảnh giải thích vấn đề tài
   chính nào? Đúng trạng thái thật của cơ sở chưa, và có nhãn minh họa khi là
   ảnh tạo không?
5. **Màu đúng ngữ nghĩa chưa?** Đỏ chỉ ở rủi ro và suy giảm; màu nhấn chỉ ở
   catalyst/dự án; đối thủ và thị trường trung tính; không màu nào xuất hiện
   chỉ vì trang trông nhạt.
6. **Có khoảng trắng vô nghĩa không?** Vùng trống lớn nào không phục vụ điểm
   nhấn? Biểu đồ ít dữ liệu có đang phình to để lấp panel không? Bảng có loãng
   trong khi chữ đầu trang lại nhỏ không?
7. **Có tràn, chồng hay lệch lưới không?** Crop riêng mép dưới, vùng giáp dải
   kết luận và chân các panel — lỗi chồng chữ gần như luôn nằm ở đó. Kiểm thêm
   ở khổ 1920 và khổ thumbnail.
8. **Nguồn và đơn vị có mặt chưa?** Mọi biểu đồ có đơn vị; chân trang có nguồn
   kèm phạm vi và kỳ; số kịch bản và minh họa được gọi đúng tên.
9. **Thực tế và dự phóng phân biệt được không?** Gạch chéo hoặc nét đứt cho dự
   phóng, nhất quán với các trang khác; giả định không trông như kết quả.
10. **Có lặp bố cục slide kề không?** Nếu trang này và trang trước cùng tỷ lệ
    chia, cùng dạng biểu đồ, cùng vị trí mọi thứ, thì câu hỏi của chúng có thật
    sự giống nhau không?
11. **Cải thiện được khả năng đọc mà không mất nội dung không?** Cắt chữ lặp
    lại số trong biểu đồ, bỏ kicker lặp, chuyển chú giải thành nhãn trực tiếp,
    chia lại diện tích theo trọng lượng bằng chứng.

## Financial QA — kiểm riêng, bằng code khi có thể

- [ ] Mọi số trên trang truy được về brief, mô hình hoặc nguồn đã ghi. Không số
      nào sinh ra trong lúc vẽ.
- [ ] Số học kiểm bằng code: tổng các phần bằng tổng, tỷ trọng cộng đủ 100% (hoặc
      ghi rõ làm tròn), tăng trưởng khớp hai mức, cầu nối cộng đúng điểm cuối.
- [ ] Phạm vi và năm của từng số giữ nguyên. Tỷ lệ ngành không thành tỷ lệ doanh
      nghiệp; kịch bản kiểm định không thành kế hoạch; mẫu số của mỗi tỷ lệ ghi rõ.
- [ ] Khái niệm dễ nhầm gọi đúng tên (bảng trong SKILL.md mục 2): lãi góp khác
      biên gộp, CFO khác FCFF, presales khác doanh thu, lỗ tồn kho tách khỏi cốt lõi.
- [ ] Không trộn bộ số của bản báo cáo khác, không tự đặt giá mục tiêu hay xác
      suất kịch bản, không bình quân kịch bản khi brief cấm.
- [ ] Thanh bắt đầu từ 0; không hai trục khác tỷ lệ; không hai đại lượng lệch cấp
      trên cùng thang; trục rút gọn có ghi rõ; đường tham chiếu có nhãn.
- [ ] Đơn vị nhất quán trong trang; số tiếng Việt đúng định dạng; phần trăm phân
      biệt điểm phần trăm.
- [ ] Chênh lệch giữa nguồn công khai và mô hình đã ghi chú trên trang và vào danh
      sách rà soát, không lặng lẽ chọn một bên.
- [ ] Dữ liệu thiếu được để trống có chủ đích hoặc diễn đạt định tính, và danh
      sách dữ liệu chưa tìm thấy có ghi nó.

## Design QA — phần nhìn tận mắt

- [ ] Đã xem trang ở khổ đầy đủ, không chỉ tin vào code chạy không lỗi.
- [ ] Bìa và trang phân chương: đã crop vùng chuyển ảnh, chạy kiểm tra mép và
      tương phản vùng chữ (xem `visual-brief-va-bia.md`). Không khung dán, không
      mép cứng, không bo góc ảnh bìa.
- [ ] Thân chữ không dưới 29 px, chú thích không dưới 25 px trên canvas 3840.
      Chật thì cắt chữ trùng lặp, không thu nhỏ thêm.
- [ ] Không badge, chip, pill hay thẻ nổi thừa; không chip tham chiếu trang;
      nhãn "Hình minh họa" tối đa một dòng; kicker không lặp tên chương hai lần.
- [ ] Nhãn số gắn trực tiếp đối tượng; % sở hữu nằm trên đường nối; tên chuỗi ở
      cuối đường thay vì chú giải rời.
- [ ] Mỗi trang có ít nhất một điểm nhấn thị giác, và điểm nhấn đó là thứ quan
      trọng nhất của trang chứ không phải vật sáng nhất tình cờ.
- [ ] Dấu tiếng Việt đúng ở mọi font và mọi cỡ; dấu câu không thừa khoảng trắng;
      số không bị ngắt dòng giữa chừng.

## QA cả deck bằng contact sheet

Đây là bước bắt buộc. Render toàn bộ trang, ghép contact sheet, và nhìn cả deck
trong một khung hình. Lỗi khuôn lặp lại không nhìn thấy được khi xem từng trang,
vì từng trang riêng lẻ đều sạch.

- [ ] **Hơn một phần ba số trang dùng cùng một bố cục?** Nếu có, quay lại tám câu
      hỏi cho những trang mà dữ liệu không đòi bố cục đó. Hai panel bằng nhau
      chạy suốt thân báo cáo là dấu hiệu chắc chắn nhất.
- [ ] Tỷ lệ chia có thay đổi theo trọng lượng bằng chứng không: 50:50, 60:40,
      70:30, ba hình, hình toàn chiều rộng?
- [ ] Ảnh còn xuất hiện sau phần giới thiệu không? Trang dự án có ảnh dự án không?
- [ ] Nhịp mật độ có nghỉ không: phân chương, trang editorial, trang hình dẫn
      xen giữa các cụm phân tích dày?
- [ ] Màu giữ vai trò suốt deck, và dự phóng gạch chéo ở mọi trang có dự phóng?
- [ ] Tiêu đề đọc nối tiếp nhau có thành một lập luận không? Đọc riêng danh sách
      tiêu đề: nó phải kể được câu chuyện của báo cáo.
- [ ] Mục lục khớp tiêu đề thật và số trang in thật; số trang liên tục; bìa không
      số theo quy ước đã chốt.
- [ ] Trang tóm tắt đọc được trong 30 giây; trang rủi ro có ngưỡng, nguồn theo dõi
      và lịch kiểm chứng; trang định giá nói rõ giả định gánh kết quả.
- [ ] Không trang nào bỏ trống khoảng một phần ba dưới, và không trang nào dày tới
      mức chữ phải thu nhỏ dưới chuẩn.

## Trước khi bàn giao

- [ ] Hai bản xuất: gốc cho in, nhẹ để gửi, và đã nói rõ bản nhẹ là bản ảnh.
- [ ] File gốc của người dùng không bị ghi đè; có bản sao trước đợt sửa lớn.
- [ ] Danh sách rà soát chốt bản cuối: chênh lệch số, dữ liệu chưa tìm thấy,
      quyết định chờ người dùng, câu hỏi người đọc kỹ sẽ đặt mà báo cáo chưa trả lời.
- [ ] Phạm vi sửa đúng như người dùng chốt; phần họ dặn giữ nguyên thì giữ nguyên.
