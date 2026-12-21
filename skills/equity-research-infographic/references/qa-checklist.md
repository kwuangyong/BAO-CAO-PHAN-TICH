# Design QA và Financial QA

- [ ] Mỗi trang cần ảnh hoặc icon có truy vấn theo nội dung, mã nếu có, ID và đường dẫn tệp đã mở kiểm tra. Trang không cần hình có lý do trong kế hoạch.
- [ ] Mỗi hình mới có hai lượt tra Kho 01 và lý do loại ứng viên. Đã kiểm tra riêng ảnh và icon, giới hạn lặp và nhãn minh họa AI. Chặn tạo mới nếu chưa tra. Không dùng cảnh minh họa để chứng minh tài sản thật.

Chạy cho từng slide trước khi xuất, rồi chạy phần cả deck bằng contact sheet.
Chưa đạt thì tự chỉnh và render lại; không bàn giao trang chưa đạt kèm lời giải
thích. Câu hỏi nào trả lời "không" cũng phải sửa được bằng một hành động cụ thể
— nếu bạn không nói được sửa thế nào, bạn chưa hiểu lỗi.

## Mười hai câu hỏi QA cho mỗi slide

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
5. **Màu đúng ngữ nghĩa chưa, và bề mặt đã được chọn chưa?** Đỏ chỉ ở rủi ro và
   suy giảm; màu nhấn chỉ ở catalyst/dự án; đối thủ và thị trường trung tính;
   không màu nào xuất hiện chỉ vì trang trông nhạt. Đồng thời: trang có bề
   mặt neo từ khoảng 12% diện tích trở lên không, hay nó là trắng phẳng với
   chart lơ lửng? Trắng phải có lý do đã ghi trong bản đồ bề mặt.
6. **Có khoảng trắng không chức năng không?** Vùng trống liền mạch nào vượt
   khoảng 6% diện tích nội dung, dải ngang trống nào cao hơn khoảng 120 px,
   padding hay gutter nào vượt chuẩn mà không có lý do gọi tên được
   (`format-chung-linh-hoat.md` mục 4)? Biểu đồ ít dữ liệu có đang phình to để
   lấp panel không, hay ngược lại co vào một phần ba trang vì trục kéo quá xa
   dữ liệu? Bảng có loãng trong khi chữ đầu trang lại nhỏ không? Chart có phải
   khối phẳng và bảng có phải lưới xám đều không — định nghĩa ở
   `loai-slide-A-M.md`? Đất thu hồi đi cho chữ và bằng chứng, không cho trang
   trí.
7. **Có tràn, chồng hay lệch lưới không, ở cả hai độ phân giải?** Crop riêng
   mép dưới, vùng giáp dải kết luận và chân các panel — lỗi chồng chữ gần như
   luôn nằm ở đó. Xem toàn trang ở 1920×1080 và 1280×720 không zoom, cộng khổ
   thumbnail; chữ nhỏ, chồng lấn hay chú thích bị cắt ở một trong hai khổ đều
   là lỗi phải tự sửa trước khi xuất.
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
12. **Trang hình dẫn đã đủ ba lớp chưa?** Trang về tài sản, cấu trúc, quy trình
    hay vị thế cần ảnh mang thông tin, chuỗi đọc đánh số và dải "đọc thế nào /
    ý nghĩa" theo `mau-truc-quan-anh-va-luan-diem.md`. Kiểm bằng ba bài thử:
    che ảnh đi có mất thông tin thật không; đọc riêng chuỗi có thành lập luận
    không; dải cuối có nói điều hình chưa nói không. Trang biểu đồ mà chữ đầu
    trang đã nói đủ cơ chế thì không ép thêm lớp.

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
- [ ] Mọi vai trò chữ đạt sàn trong `format-chung-linh-hoat.md` mục 2: thân
      38, nhãn giá trị 36, nhãn trục 34, ô bảng 36 (dày 34), chú thích/đơn vị
      33, nguồn 30 trên canvas 3840. Chật thì thu hồi đất chết, biên tập hoặc
      chia trang — không thu nhỏ chữ để ép khung.
- [ ] Đã xem toàn trang ở 1920×1080 và 1280×720, không zoom. Ở 1280 nhãn năm,
      đơn vị, đường tham chiếu, gạch chéo dự phóng và dấu tiếng Việt chồng tầng
      vẫn phân biệt được; báo cáo tự động (hộp chữ dưới sàn, tràn, chồng chữ,
      tương phản, ngân sách từ) không còn lỗi cứng.
- [ ] Số từ phân tích trong ngân sách của loại trang, không ý nào vượt 4 dòng
      vì lặp lại số trong hình. Trang thừa đất đã cho đất cho bằng chứng hoặc
      phân tích sâu hơn, không cho padding và trang trí.
- [ ] Không badge, chip, pill hay thẻ nổi thừa; không chip tham chiếu trang;
      nhãn "Hình minh họa" tối đa một dòng; kicker không lặp tên chương hai lần.
- [ ] Nhãn số gắn trực tiếp đối tượng; % sở hữu nằm trên đường nối; tên chuỗi ở
      cuối đường thay vì chú giải rời.
- [ ] Mỗi trang có ít nhất một điểm nhấn thị giác, và điểm nhấn đó là thứ quan
      trọng nhất của trang chứ không phải vật sáng nhất tình cờ.
- [ ] Dấu tiếng Việt đúng ở mọi font và mọi cỡ; dấu câu không thừa khoảng trắng;
      số không bị ngắt dòng giữa chừng.

## QA riêng cho trang ảnh + chuỗi đọc + dải ý nghĩa

Áp dụng cho họ trang trong `mau-truc-quan-anh-va-luan-diem.md`, ngoài phần
chung ở trên.

- [ ] Chấm đánh số nằm **trên ảnh tại đúng hạng mục** và khớp dải chú thích
      dưới ảnh; đọc được ở 1920, 1280 và thumbnail. Tối đa khoảng sáu hạng mục,
      phần còn lại xuống thẻ chữ.
- [ ] Ảnh tạo có tuyên bố minh họa nguyên lý trong dòng nguồn, và dòng phụ
      dưới tiêu đề nhắc ngắn khi ảnh chiếm phần lớn trang. Không số nào suy
      ra từ ảnh; không chữ giả còn sót trên thân nhà, thùng hàng hay máy móc.
- [ ] Trạng thái trong ảnh khớp trạng thái thật: đang xây thì có cần cẩu và kết
      cấu dở dang, và phần định lượng gạch chéo hạng mục tương lai. Định lượng
      đứng cạnh ảnh, cùng đơn vị trong cùng một thang thanh.
- [ ] Chuỗi đọc 3–5 bước, thứ tự có nghĩa (đảo hai bước là hỏng), mỗi bước một
      cơ chế cụ thể kèm số khi có số thật. Bước cuối là mặt trái sinh ra từ
      cùng cơ chế, hoặc điều kiện kiểm chứng có lý do rõ.
- [ ] Dải ý nghĩa 2–3 ý, mỗi ý chạm một dòng tài chính gọi tên được, ít nhất
      một ý là giới hạn của lợi thế. Không ý nào lặp biểu đồ, không nhãn
      "Insight"/"Key Takeaway", và người đọc kỹ phải có thể không đồng ý với
      từng ý — không ai không đồng ý được thì ý đó không chứa thông tin.
- [ ] Tỷ trọng trên luồng và kênh đầu ra ghi rõ mẫu số ngay tại chỗ; hộp hợp
      nhất và lưu ý mẫu số có mặt khi luồng nội bộ đáng kể. Hai loại mũi tên
      (sở hữu và luồng) khác hẳn nhau, chú giải ngay dưới tiêu đề.
- [ ] SWOT đủ bằng chứng thật cho cả bốn ô, mỗi luận điểm gắn một tác động kinh
      tế, không chấm điểm bịa. Thiếu bằng chứng thì đã chuyển sang dạng khác
      thay vì bịa cho đủ 2×2. Dải cuối đọc tương tác giữa các ô, không tóm tắt
      lại từng ô.
- [ ] Ngành không có nhà máy thì asset là dòng vốn, khách hàng hoặc cấu trúc
      sản phẩm với cùng logic chú thích + chuỗi đọc + dải ý nghĩa, không phải
      isometric công nghiệp hay tòa nhà văn phòng chung chung.
- [ ] Badge chỉ còn chấm số, nhãn sở hữu trên đường nối và nhãn neo dưới ảnh
      trung tâm. Chữ không dưới chuẩn; chật thì đã cắt bước, cắt ý hoặc tách
      trang chứ không thu nhỏ.

## Chặn xuất khi thiếu bằng chứng hoặc lạm dụng trang trí

- [ ] Ghi theo trang loại, câu hỏi, số đồ thị và lý do nếu là trang thuần mô tả. Mọi trang phân tích có tối thiểu 2 đồ thị định lượng độc lập phía dưới phần phân tích. Từng hình trả lời câu hỏi khác nhau. Bảng, KPI, ảnh, đồ thị trùng và các chuỗi trên cùng vùng vẽ không được tính thêm.
- [ ] Tái tính được chênh lệch từ số thực tế có nguồn, kỳ, đơn vị, phạm vi và mốc so sánh. Kiểm tra % với điểm phần trăm, tách thực hiện và dự phóng.
- [ ] Có cơ chế được chứng minh hoặc giả thuyết ghi rõ, hệ quả cụ thể và dữ liệu để kiểm chứng. Câu thay được mã tùy ý hoặc chỉ đọc lại đồ thị phải viết lại.
- [ ] Thử bỏ từng badge, mảng tô xanh và viền bao. Nếu ý nghĩa vẫn rõ, phải bỏ. Không coi tỷ lệ phủ màu là lý do thêm trang trí.
- [ ] Nếu thiếu dữ liệu, ghi phần còn thiếu, bổ sung nguồn hoặc gộp trang trước khi xuất. Không hạ cỡ chữ hay tự tạo số.

## Cổng chặn chữ — lỗi chữ chặn xuất PDF

Đây là cổng cứng, không phải cảnh báo. Pipeline phải ném lỗi và không xuất PDF
khi còn bất kỳ lỗi nào trong bốn loại: **chữ bị cắt** (đoạn vượt hộp, một dòng
bị hàm clip cắt cụt, ô bảng tràn, câu bị thay bằng dấu ba chấm), **chồng chữ**
(gồm chồng chân trang), **tràn khỏi trang**, và **chữ dưới sàn typography**.
Hàm vẽ chữ đo thật và ghi lỗi ở cả ba tầng đoạn/dòng/ô bảng, vì hàm clip một
dòng cắt âm thầm chính là chỗ từng cho lọt hàng loạt nhãn cụt. Khi cổng trượt,
pipeline vẫn ghi ảnh trang và báo cáo QA để sửa, đồng thời xóa PDF cũ cùng tên
để không ai nhặt nhầm bản cũ tưởng là bản mới.

Cách sửa hợp lệ: biên tập ngắn lại mà giữ ý và số, tăng vùng chữ (ảnh nhường
đất sau khi đo chữ thật), giảm số ý, hoặc chia trang. Không thu nhỏ chữ dưới
sàn, không cắt mất giới hạn mô hình hay số quan trọng; hàm chọn câu vừa hộp chỉ
giữ câu nguyên vẹn và ưu tiên câu chứa giới hạn/con số. Bảng xuống dòng thật
trong ô và chỉ thu khoảng đệm khi cần vừa khung. Chân trang tối đa hai dòng.

- [ ] Báo cáo QA ghi rõ 0 lỗi cắt/chồng/tràn/dưới sàn, và PDF chỉ tồn tại sau
      khi cổng đạt.
- [ ] Không câu nào kết thúc bằng dấu ba chấm thay cho phần bị cắt; không nhãn
      sơ đồ nào bị hình đè lên (hộp nhỏ thì bỏ nhãn, tiêu đề thẻ đã gọi tên).

## Đo điểm nhấn bằng code — nền trắng là chuẩn

Thân báo cáo trắng sạch là quyết định đã chốt sau khi nền màu theo chương bị
chê rối trên bản thật. Vì vậy tỷ lệ trắng không còn là lỗi, và ngưỡng trắng cũ
đã bị gỡ. Thứ QA phải bắt là trang trắng mà **không có điểm nhấn thật**: gần
như không vùng đậm, không màu bão hòa, không ảnh, chỉ chart xám và chữ. Cách
sửa trang như vậy luôn là thêm ảnh quy trình đúng bước, icon, panel số neo hoặc
chart có cấu trúc màu — không bao giờ sơn lại nền.

Đo trên PNG cuối, in bảng cho mọi trang: tỷ lệ trắng/nhạt (để tham khảo), tỷ lệ
đậm, tỷ lệ màu bão hòa, và chữ nhỏ nhất ở 1920/1280. Trang nội dung có màu bão
hòa và vùng đậm đều rất thấp thì gắn cờ "thiếu điểm nhấn" kèm hướng sửa; trang
phụ lục nguồn và bảng tra cứu được phép khô nếu đã ghi lý do. Chuỗi nhiều trang
thiếu điểm nhấn liên tiếp là lỗi nhịp của cả chương, kể cả khi từng trang riêng
lẻ trông sạch.

- [ ] Mọi trang nội dung chỉ được điểm nhìn đầu tiên ở thumbnail: ảnh, số neo
      đậm, thang màu hay sơ đồ luồng.
- [ ] Icon nét mảnh có mặt cạnh KPI, bước timeline và chỉ tiêu theo dõi; icon
      đúng vật thể, không phải trang trí ngẫu nhiên.
- [ ] Ảnh quy trình đúng bước và đúng trạng thái, nhãn trạng thái nằm ngay trên
      ảnh; ảnh tương lai ghi "minh họa tương lai" và không đứng cạnh số tiến độ.
      Một asset tối đa hai lần, minh họa nguyên lý ghi một lần mỗi trang.
- [ ] Bìa và trang luận điểm là hai bề mặt đậm duy nhất; đầu trang thân báo cáo
      chỉ có dấu nhấn nhỏ và kẻ mảnh, không dải đậm phủ đỉnh.

### Kiểm chart khối phẳng và bảng lưới đều

Số đo bề mặt không bắt được mọi lỗi: một heatmap xám nâu lớn dễ dàng đạt
phép đo điểm nhấn mà vẫn không mã hóa gì bằng màu. Vì vậy kiểm thêm, từng hình:

- [ ] Không chart nào có hai trong bốn dấu hiệu "khối phẳng chưa đạt" trong
      `loai-slide-A-M.md`. Đặc biệt soi sơ đồ cân đối, cột lịch sử và football
      field — ba dạng hỏng thường nhất.
- [ ] Mỗi chart có một điểm nhấn màu chỉ được ở thumbnail; bối cảnh trung tính
      cùng hệ chứ không đen tuyền.
- [ ] Heatmap dùng thang thật của palette: đầu đậm có hiệu kênh RGB khoảng 30
      trở lên, hai đầu chênh độ sáng ít nhất khoảng 35 điểm phần trăm, ô cơ sở
      đóng khung, chữ trong ô đạt 4,5:1.
- [ ] Hai đại lượng lệch nhau hơn khoảng tám lần không chung thang cột; trục
      football field không kéo xa hơn dữ liệu quá khoảng 15% mỗi phía.
- [ ] Thanh, cột và mini-bar đều từ gốc 0 qua một hàm thang chung; khoảng
      kịch bản là khoảng thật, không phải dấu vị trí trang trí.
- [ ] Không bảng nào là lưới xám đều: hệ nhấn ba nấc có mặt, dải màu cho nhóm
      dòng, cột dự phóng thấy được ở thumbnail, mini-bar chỉ ở cột so được
      thật. Bảng đầy dấu gạch đã được tách phần có số thật.
- [ ] Tương phản từ 4,5:1 cho thân, nhãn, chú thích, ô bảng và dòng nguồn trên
      mọi bề mặt, kể cả kem và ô heatmap; văn bản chính charcoal/xám đậm, chữ
      trên panel đậm là kem của palette, đỏ chỉ ở rủi ro và số âm. Chỉ tiêu đề
      đậm và KPI lớn được xuống 3:1.

## QA cả deck bằng contact sheet

Đây là bước bắt buộc, và nó diễn ra **trước khi xuất**, không phải sau khi đã
gắn PDF. Render toàn bộ trang, ghép contact sheet, nhìn cả deck trong một
khung hình, rồi đặt bảng đo W/P/A cạnh contact sheet đó. Lỗi khuôn lặp lại và
lỗi cả deck trôi về trắng đều không nhìn thấy được khi xem từng trang, vì từng
trang riêng lẻ đều sạch. Ở khổ contact sheet, câu hỏi đầu tiên rất đơn giản:
deck này có màu và có hình suốt từ đầu tới cuối không, hay nó nhạt dần sau
phần giới thiệu?

- [ ] **Hơn một phần ba số trang dùng cùng một bố cục?** Nếu có, quay lại tám câu
      hỏi cho những trang mà dữ liệu không đòi bố cục đó. Hai panel bằng nhau
      chạy suốt thân báo cáo là dấu hiệu chắc chắn nhất.
- [ ] Tỷ lệ chia có thay đổi theo trọng lượng bằng chứng không: 50:50, 60:40,
      70:30, ba hình, hình toàn chiều rộng?
- [ ] Phân bố hình mang thông tin (ảnh có chú thích, vật thể gắn số, bản đồ, sơ đồ cơ chế; biểu đồ/bảng không tính): không quá 3 trang nội dung liên tiếp thiếu hình, chuỗi chạm 3 phải ghi lý do từng trang; ít nhất 40% trang nội dung có hình; mọi chương từ 4 trang có ít nhất một; trang dự án vật chất bắt buộc có ảnh đúng trạng thái; một asset tối đa hai lần, lần thứ hai là cắt khác/chú thích khác/so sánh. Code phải ghi nhận hình theo trang và in bản đồ phân bố, không chỉ đếm nhãn layout — họ layout hai panel phải gom lại trước khi đếm chuỗi.
- [ ] Mọi hạng mục nhìn thấy trong ảnh có tồn tại thật ở doanh nghiệp này không, cơ chế có đúng không, và trạng thái trong ảnh có khớp mốc công bố mới nhất không?
- [ ] Trang không có ảnh: nó có vật thể nào đứng sau con số không, và nếu có thì vì sao vật thể đó không có mặt?
- [ ] Nhịp mật độ có nghỉ không: phân chương, trang editorial, trang hình dẫn
      xen giữa các cụm phân tích dày?
- [ ] Cổng chặn chữ đạt 0 lỗi chưa, và bảng đo điểm nhấn có trang nội dung nào
      gần như không vùng đậm/màu bão hòa không? Trang bị gắn cờ phải thêm ảnh,
      icon, panel số neo hoặc chart có cấu trúc màu, hoặc ghi lý do khô hợp lệ;
      không sửa bằng cách sơn nền.
- [ ] Nhìn contact sheet ở khổ nhỏ: chart nào thành khối đen hoặc khối xám
      không phân biệt được, bảng nào thành vệt xám đều? Những trang đó sửa
      trước khi xuất, kể cả khi số đo của chúng đạt.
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
