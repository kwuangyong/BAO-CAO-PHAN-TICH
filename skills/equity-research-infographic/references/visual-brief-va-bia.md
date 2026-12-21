# Ảnh, Visual Brief và kỹ thuật hòa bìa vào background

## Luật bìa, nói thẳng trước

**Ảnh bìa phải hòa trực tiếp vào background.** Người đọc nhìn thấy một khung
hình duy nhất, không phải một nền phẳng cộng một tấm ảnh đặt lên trên. Ba
dạng lỗi bị cấm tuyệt đối:

1. **Khung ảnh dán lên nền** — ảnh chữ nhật có lề nền bao quanh, dù lề mỏng.
2. **Mép cắt cứng** — đường thẳng đứng hoặc ngang nơi ảnh dừng đột ngột và nền
   bắt đầu, kể cả khi đường đó nằm đúng lưới.
3. **Bo góc ảnh bìa** — bo góc là ngôn ngữ của thẻ trong trang nội dung; trên
   bìa nó khai ngay rằng ảnh là một vật được dán vào.

Luật này áp dụng cho bìa, trang phân chương và mọi ảnh lớn chiếm mép trang.
Ảnh nhỏ trong nút sơ đồ luồng hay trong cột nội dung thì được có khung, vì ở
đó nó là một đối tượng trong sơ đồ, không phải nền của trang.

## Bốn kỹ thuật hòa ảnh, chọn theo ảnh

### 1. Full-bleed + gradient scrim (mặc định, dùng được nhiều nhất)

Ảnh phủ kín cả trang, tràn qua mọi mép. Một lớp gradient tối (scrim) đậm dần
về phía đặt chữ tạo vùng chữ an toàn, trong khi phía còn lại giữ nguyên ảnh.
Ưu điểm: ảnh thở hết cỡ, không có mép nào để lộ, và trang có chiều sâu ngay
cả ở vùng chữ vì ảnh vẫn còn đó dưới lớp tối.

Điều kiện: ảnh phải có một phía tương đối yên — bầu trời, tường nhà xưởng,
khoảng tối, vùng mờ tiền cảnh. Nếu chủ thể nằm giữa và chi tiết phủ kín khung,
hãy tạo lại ảnh với Visual Brief ghi rõ vị trí đặt chữ, thay vì tăng scrim tới
mức giết cả ảnh.

Scrim đi theo hai trục khi cần: đậm về phía chữ và đậm thêm ở chân trang nơi
có ngày tháng hoặc khuyến nghị. Màu scrim là màu nền của báo cáo ở bản rất đậm,
không phải đen thuần — đen thuần làm ảnh trông như bị phủ nhựa.

### 2. Masking tan một phía

Nền phẳng giữ một phần trang, ảnh chiếm phần còn lại và **tan dần vào nền**
qua một dải chuyển mềm. Đây là kỹ thuật của nhiều bìa công nghiệp tốt: cuộn
sản phẩm và thân máy tối dần rồi mất hẳn vào xanh đậm, không có đường ranh
giới nào cả.

Ba thông số quyết định nó đạt hay không:

- **Độ rộng dải chuyển:** tối thiểu 8–12% chiều ngang trang, thoải mái hơn là
  15–25%. Dải hẹp hơn 5% đọc thành mép mờ, vẫn là mép.
- **Đường cong chuyển:** dùng đường cong chữ S (smoothstep), không dùng tuyến
  tính. Tuyến tính tạo hai vệt gãy sáng ở hai đầu dải mà mắt bắt được ngay.
- **Điểm bắt đầu:** đừng để nền phẳng giữ tới đúng giữa trang rồi mới chuyển,
  trừ khi cụm chữ thật sự cần nửa trang. Ảnh bị nén vào nửa còn lại và tiền
  cảnh bị cắt cụt là lỗi cân trang phổ biến nhất của kỹ thuật này.

### 3. Khớp màu và ánh sáng giữa ảnh và nền

Kỹ thuật này không thay thế hai kỹ thuật trên; nó làm chúng không lộ.

- **Lấy màu nền từ chính ảnh.** Lấy mẫu vùng tối nhất của ảnh ở phía sẽ tan,
  rồi kéo nó về màu chủ đạo của báo cáo. Dải chuyển khi đó chỉ phải làm tối đi,
  không phải bắc cầu giữa hai màu xa nhau. Nền sáng hơn ảnh thì gradient nào
  cũng lộ.
- **Màu nhấn cũng lấy từ ảnh.** Vàng của nhãn khớp màu sản phẩm dưới ánh sáng
  ấm; xanh nhấn khớp thân máy. Chữ trông như thuộc về cùng khung hình.
- **Chỉnh ảnh về cùng nhiệt độ màu** với palette trước khi ghép: cân bằng
  trắng, hạ bão hòa vùng không phải chủ thể, và cho vùng tối của ảnh ngả về màu
  chủ đạo thay vì đen trung tính.
- **Ánh sáng tiếp nối:** một vệt sáng rất mờ hoặc kết cấu chất liệu ngành ở độ
  mờ thấp kéo từ ảnh sang nền phẳng, để nền không chết. Mờ tới mức chỉ thấy khi
  nhìn kỹ; thấy rõ là đã quá tay.

### 4. Editorial split có vật trung gian

Khi ảnh không tan được (ảnh kiến trúc sáng, phối cảnh dự án, ảnh sản phẩm nền
trắng), đừng ép gradient. Cho một vật thật bắc cầu qua ranh giới: sản phẩm
tiền cảnh cắt nền đặt chồng qua cả hai phía, đường chân trời hoặc đường ống kéo
dài thành nét vẽ, bản đồ mờ tiếp nối từ ảnh vị trí. Ranh giới vẫn tồn tại về
hình học nhưng mắt không đọc nó thành mép dán, vì có thứ đi xuyên qua.

## Vùng chữ an toàn

- Quyết định vùng chữ **trong Visual Brief, trước khi tạo ảnh**: "một phần ba
  trái yên, tối, không chi tiết quan trọng; chủ thể lệch phải". Tạo ảnh xong
  mới tìm chỗ đặt chữ là làm ngược.
- Tương phản chữ trên ảnh kiểm bằng số, không bằng cảm giác: chữ sáng trên vùng
  scrim cần nền hiệu dụng đủ tối ở mọi điểm dưới chữ, kể cả điểm sáng nhất.
  Hàm `text_zone_contrast` trong template đo việc này.
- Không đặt chữ đè lên mặt người, logo máy, hay chi tiết sáng tối lẫn lộn.
  Không dùng bóng đổ chữ để cứu một vùng chữ tồi.
- Cụm chữ bìa cân với ảnh: chủ thể nặng ở phải thì chữ ở trái và ngược lại;
  đường chân trời của ảnh là một đường lưới tự nhiên để neo tiêu đề.

## Kiểm tra mép trước khi xuất

Bốn kiểm tra, mất hai phút, bắt gần hết lỗi bìa:

1. **Crop vùng chuyển** ở khổ đầy đủ và xem riêng. Có đường thẳng nào không,
   có vệt gãy sáng ở hai đầu dải chuyển không, chi tiết ảnh có bị cắt cụt giữa
   chừng một vật quan trọng không?
2. **Thu nhỏ về 480 px chiều ngang.** Ở khổ thumbnail, mép dán và khoảng trống
   chết lộ rõ hơn ở khổ đầy đủ. Bìa cũng sẽ được xem ở khổ này trong email.
3. **Lấy mẫu màu theo hàng ngang** qua vùng chuyển: màu phải đi một chiều từ
   nền sang ảnh. Một bước nhảy đột ngột giữa hai cột kề nhau là mép cứng, dù
   mắt chưa chắc đã thấy trên màn hình sáng.
4. **Đếm khoảng trống chết:** có vùng nền phẳng nào lớn hơn khoảng một phần tư
   trang mà không có chữ, ảnh hay ánh sáng tiếp nối không? Có thì phân bổ lại
   diện tích, đừng thêm KPI.

## Code sẵn trong template

`templates/report_common.py` có sẵn:

| Hàm | Việc |
|---|---|
| `cover_full_bleed(img, scrim_color, side, strength)` | Ảnh kín trang + scrim chữ S về phía chữ, thêm scrim chân trang tùy chọn |
| `cover_side_fade(img, bg, fade_start, fade_end, side)` | Masking tan một phía vào nền phẳng, đường cong smoothstep |
| `sample_dark_color(img, side)` | Lấy màu nền từ vùng tối của ảnh ở phía sẽ tan |
| `text_zone_contrast(page, box)` | Độ sáng lớn nhất và trung bình dưới vùng chữ |
| `seam_report(page, y)` | Bước nhảy màu lớn nhất theo hàng ngang — phát hiện mép cứng bằng số |

Chạy `seam_report` và `text_zone_contrast` trong script bìa và in kết quả ra.
Bìa đạt khi không có bước nhảy nào lớn bất thường trong vùng chuyển và vùng chữ
đủ tối ở điểm sáng nhất.

---

## Bề mặt trang và ảnh trong thân báo cáo

Luật bìa ở trên là trường hợp chặt nhất của một luật rộng hơn: **ảnh hòa vào
trang, và trang có bề mặt đã chọn**. Thân báo cáo hỏng theo cách ngược với
bìa — không phải ảnh dán lên nền, mà là không có bề mặt nào cả, chỉ có trắng
và vài khối chart lơ lửng. Hệ bề mặt và vai trò từng loại nằm ở SKILL.md mục
5; phần này nói cách thực hiện.

### Chọn bề mặt trước khi chọn ảnh

Nền trang suy từ Sector Profile cùng lúc với palette, không chọn lại từng
trang theo cảm hứng. Một báo cáo cần đủ bộ sau, ghi thành giá trị màu thật
trong Visual Design Plan: nền thân báo cáo (kem hoặc màu ngành rất nhạt),
panel bằng chứng, panel đậm, nền dự phóng ấm, nền rủi ro nhạt, và màu chữ phụ
cho **từng** bề mặt. Thiếu màu chữ phụ theo bề mặt là lý do chữ xám nhạt cứ
trượt tương phản trên kem.

Rồi bản đồ bề mặt gán mỗi trang một tổ hợp. Nhịp tốt thường trông thế này:
trang ảnh tràn hoặc panel đậm mở cụm, vài trang kem có panel bằng chứng ở
giữa, trang bảng dày trắng có chủ đích khi số gốc cần tra cứu, rồi lại một
trang neo đậm cho định giá hoặc rủi ro. Nhịp hỏng là mười trang cùng một nền
và cùng một tỷ lệ chia, dù nền đó là kem chứ không phải trắng.

### Bốn cách ảnh ngồi trong trang nội dung

| Cách | Khi nào | Kỹ thuật |
|---|---|---|
| **Tràn mép, tan vào nền** | Ảnh là nhân vật chính hoặc neo của trang phân tích | Ảnh chạm ít nhất một mép trang, tan về phía chữ bằng dải chuyển smoothstep 8–20% chiều ngang; nền trang lấy từ vùng tối hoặc vùng ấm của chính ảnh |
| **Panel ảnh có scrim** | Ảnh gánh một vùng bằng chứng, có chữ hoặc chấm đánh số chồng lên | Scrim chức năng ở phần đặt chữ, màu scrim là màu đậm của palette chứ không đen thuần; tương phản kiểm ở điểm sáng nhất dưới chữ |
| **Vật thể trong sơ đồ** | Nút chuỗi giá trị, khối cân đối, đầu thanh xếp hạng, thẻ rủi ro | Khung được phép vì ảnh là đối tượng trong sơ đồ; cùng góc máy, hướng sáng và nhiệt độ màu cho cả bộ; nền ảnh yên để không tranh với nhãn |
| **Chất liệu nhỏ** | Góc ô ma trận, dải chương, mép mục lục | Macro chất liệu thật của ngành, hạ bão hòa hoặc phủ màu palette ở độ mờ thấp để nó là chất liệu chứ không phải một tấm ảnh nữa |

Ảnh chữ nhật có lề trắng bao quanh, đặt giữa một panel trắng, không thuộc
cách nào trong bốn cách trên. Đó là dạng "ảnh minh họa đính kèm" và nó gần như
luôn trượt bài kiểm tra che ảnh.

### Tông màu: ảnh phải thuộc về palette

Ảnh lấy từ nhiều nguồn sẽ kéo trang về nhiều thế giới màu khác nhau. Trước
khi ghép, đưa mọi asset về cùng một xử lý: cân bằng trắng theo nhiệt độ của
palette, hạ bão hòa vùng không phải chủ thể, cho vùng tối ngả về màu chủ đạo
thay vì đen trung tính, và khi ảnh ngồi trên kem thì làm ấm vùng sáng của ảnh
cho khớp giấy. Ảnh tạo bằng AI ghi thẳng palette và ánh sáng trong Visual
Brief để đỡ phải cứu về sau. Kiểm nhanh: thu cả trang về thumbnail, ảnh nào
trông như cắt từ tài liệu khác là ảnh chưa qua xử lý tông.

### Kích thước và vai trò bố cục

- Ảnh neo của trang phân tích chiếm khoảng 12–30% diện tích nội dung. Nhỏ hơn
  khoảng 8% thì nó là tem dán; lớn hơn một phần ba thì nó đang lấy đất của
  bằng chứng, trừ khi trang thuộc họ hình dẫn.
- Ảnh đặt ở mép hoặc ở đầu cụm bằng chứng nó neo, không đặt ở góc còn trống
  sau khi xếp xong mọi thứ. Nếu vị trí của ảnh được quyết định sau cùng, nó
  gần như chắc chắn là trang trí.
- Một trang một ảnh gánh vai trò chính. Vật thể nhỏ trong sơ đồ không tính vào
  luật này, nhưng chúng phải cùng một bộ xử lý.
- Chữ chồng lên ảnh chỉ khi vùng chữ đã được quyết định trong Visual Brief và
  scrim đủ đậm. Không bóng đổ chữ để cứu vùng chữ tồi, không hộp trắng mờ đặt
  lên ảnh — hộp mờ là mép dán phiên bản khác.

### Tương phản, đo chứ không cảm

Chữ thân, nhãn, chú thích và dòng nguồn tối thiểu 4,5:1 trên bề mặt của nó;
chỉ KPI lớn và tiêu đề đậm cỡ lớn được xuống 3:1. Nhãn trong ô heatmap và
trong khối chart cũng 4,5:1 nên màu chữ phải đổi theo độ sáng của ô. Văn bản
chính trên nền sáng là charcoal/xám đậm, chữ trên panel đậm dùng kem của
palette, đỏ chỉ cho rủi ro và số âm. Bảng theo từng bề mặt nằm ở
`format-chung-linh-hoat.md` mục 3.
Đường lưới, nét đứt tham chiếu và chấm đánh số phải còn thấy ở khổ 1280; lưới
nhạt tới mức biến mất khi thu nhỏ thì hoặc đậm lên, hoặc bỏ hẳn và dựa vào
nhãn trực tiếp.

Kỷ luật hạng mục không đổi khi ảnh được cho nhiều đất hơn: mẫu tham khảo cho
cách tư duy, không cho danh sách tài sản. Cảng, kho, dây chuyền hay nhà máy
thứ hai chỉ xuất hiện khi hồ sơ nghiên cứu xác nhận doanh nghiệp có nó, kèm
cơ chế và trạng thái thật. Ảnh lớn hơn làm hạng mục bịa trông đáng tin hơn,
nên trường bằng chứng tồn tại trong Visual Brief càng phải chặt.

---

## Visual Brief cho mọi ảnh lớn

Viết brief trước khi tạo hoặc chọn ảnh. Mười trường:

```markdown
### Ảnh: [tên file dự kiến] — trang [số, loại slide]
- Mục đích: ảnh này giải thích vấn đề tài chính nào?
- Ngành: [từ Sector Profile]
- Đối tượng: vật/cơ sở cụ thể, trạng thái thật (đang xây / đang chạy / hoàn thành)
- Góc máy: thấp/ngang/flycam/isometric; chủ thể lệch phía nào
- Phong cách: cinematic industrial / product / macro / conceptual...
- Bảng màu: màu chủ đạo của báo cáo + chất liệu ngành
- Ánh sáng: hướng sáng, giờ trong ngày, tương phản
- Tỷ lệ: khổ cần dùng thật, kể cả phần sẽ tan vào nền
- Vị trí đặt chữ: vùng yên ở đâu, rộng bao nhiêu
- Liên hệ nội dung: số hoặc luận điểm nào trên trang mà ảnh này neo vào
```

Prompt tạo ảnh luôn kèm "no text, no numbers, no logos, no watermark". Ảnh AI
vẽ chữ tiếng Việt luôn sai dấu và vẽ biểu đồ luôn sai tỷ lệ, nên toàn bộ chữ,
số, bảng, biểu đồ, bản đồ và quốc kỳ đều do code vẽ từ dữ liệu kiểm chứng.

### Trường bổ sung khi ảnh sẽ mang chú thích

Ảnh trong họ trang tài sản/cấu trúc/quy trình không đứng một mình: chấm đánh
số, mũi tên và KPI sẽ bám vào bố cục của nó, nên brief phải chốt bố cục đó
trước. Chi tiết từng loại nằm ở `mau-truc-quan-anh-va-luan-diem.md`; phần
chung là:

- **Danh sách hạng mục theo thứ tự đánh số**, thường là thứ tự dòng chảy, kèm
  vị trí tương đối và trạng thái thật của từng hạng mục. Ảnh trả về thiếu một
  hạng mục trong danh sách, hoặc vẽ hạng mục đang xây như đã hoàn thành, là
  ảnh phải tạo lại.
- **Chỗ chừa cho chú thích:** khoảng trống quanh từng hạng mục để đặt chấm số,
  các khối tách nhau rõ thay vì dính thành một khối, và không chi tiết quan
  trọng nào nằm đúng chỗ chấm sẽ đứng.
- **Tính nhất quán của cả bộ ảnh:** chuỗi giá trị và org chart dùng cùng góc
  máy, hướng sáng và nhiệt độ màu cho mọi nút; minh họa cũ → mới dùng cùng góc
  máy và đường chân trời cho cả hai cảnh. Brief từng ảnh riêng lẻ mà không có
  trường này sẽ cho ra một bộ ảnh trông như cắt từ nhiều tài liệu.
- **Điều ảnh không được ngụ ý:** tỷ lệ quy mô chính xác, khoảng cách thật, số
  dây chuyền, tỷ lệ hoàn thành. Số chính xác nằm ở thanh và chữ do code vẽ
  cạnh ảnh.

## Loại asset và khi nào dùng

| Asset | Trang hợp |
|---|---|
| Cinematic industrial photography | Bìa, phân chương, dự án |
| Isometric factory / plant | Công suất, quy trình, mở rộng trước–sau |
| Product photography | Sản phẩm, cơ cấu doanh thu, bìa tiêu dùng |
| Raw material macro | Nguyên liệu, định mức, biên |
| Infrastructure | Điện, cảng, khu công nghiệp, hạ tầng |
| Logistics | Vốn lưu động, phân phối, xuất khẩu |
| Process | Nút trong chuỗi giá trị |
| Conceptual financial | Ngân hàng, chứng khoán, bảo hiểm — dòng vốn, không nhà máy |
| Flycam / vị trí thật | Bất động sản, quỹ đất, nhà máy theo địa lý |

## Kỷ luật ảnh

- **Ảnh thật thắng ảnh AI** khi có: cơ sở thật, dự án thật, sản phẩm thật.
  Ảnh AI lấp chỗ không có ảnh thật, không thay ảnh thật vì trông bóng hơn.
- **Ảnh AI không phải bằng chứng.** Phân biệt thật với minh họa bằng một dòng
  nhãn mỗi trang. Phối cảnh dự án ghi là phối cảnh. Nhà máy đang xây vẽ đang
  xây, có cần cẩu và kết cấu dở dang. Isometric cụm tài sản là minh họa nguyên
  lý chứ không phải mặt bằng đo đạc hay bằng chứng tiến độ: dòng nguồn nói rõ
  vị trí và tỷ lệ hạng mục không phải vị trí thực tế, và không số nào trên
  trang được suy ra từ ảnh.
- **Không lặp ảnh vô lý.** Một ảnh xuất hiện lần thứ hai phải mang thông tin
  mới (cắt khác, chú thích kỹ thuật, so sánh trước–sau). Lặp để lấp chỗ thì bỏ.
- **Ảnh phải còn xuất hiện sau phần giới thiệu.** Deck mà ảnh biến mất sau
  trang mười và phần còn lại là panel biểu đồ đã mất lớp editorial; trang dự
  án, trang ngành và trang phân chương là chỗ ảnh quay lại tự nhiên nhất.
- Người trong ảnh: công nhân và khách hàng thật làm trang có quy mô người, nhưng
  không dùng ảnh người mẫu cười trước máy móc. Không mascot, không icon hoạt hình.
- Kiểm tra ảnh tạo ở khổ đầy đủ: tay, chữ giả trên thùng hàng, đường ống nối vào
  hư không, máy móc lai hai ngành. Lỗi này người trong ngành thấy ngay.

## Trường bắt buộc: hạng mục và bằng chứng tồn tại

Mọi Visual Brief phải có tên hạng mục, tài liệu xác nhận doanh nghiệp có nó, cơ chế vận hành thật, trạng thái tại ngày báo cáo, và điều ảnh không được ngụ ý (thiết bị không có thật, tiến độ đi trước công bố, tài sản của bên thứ ba vẽ thành của doanh nghiệp). Brief thiếu trường này thì chưa được tạo ảnh.
