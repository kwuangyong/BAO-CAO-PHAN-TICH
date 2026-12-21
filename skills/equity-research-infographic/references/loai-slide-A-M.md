# Mười ba loại slide (A–M) và các loại phụ

Chọn loại bằng câu hỏi của trang và cấu trúc dữ liệu của nó, không bằng vị
trí của trang trong mục lục. Một chương tài chính có thể chứa một trang K,
một trang H và một trang J; đó là điều tốt.

Trước khi vào từng loại, bảng tra nhanh từ cấu trúc dữ liệu sang hình:

| Cấu trúc dữ liệu | Hình đúng |
|---|---|
| Phân cấp, sở hữu | Organization chart |
| Thời gian, mốc sự kiện | Timeline có trục thật |
| Thời gian, đại lượng | Đường xu hướng; cột khi từng kỳ là một quyết định riêng |
| Luồng, quy trình | Sơ đồ luồng có mũi tên |
| So sánh | Thanh xếp hạng, bảng xếp hạng |
| Cơ cấu | Donut (ít lát), thanh chồng — ghi rõ phạm vi tỷ lệ |
| Quan hệ hai biến | Scatter |
| Không gian | Bản đồ |
| Phân rã thay đổi | Waterfall nổi / cầu nối |
| Khoảng giá trị | Football field, thang kịch bản |
| Độ nhạy hai biến | Ma trận nhiệt, đánh dấu ô cơ sở |
| Ngưỡng | Đường cắt nhau + mốc hòa vốn |
| Điều kiện, quyết định | Trigger card, cây quyết định |

---

## Chuẩn chart và bảng editorial

Bảng trên chọn *dạng* hình. Mục này quy định hình đó phải được vẽ tới mức nào
mới tính là đạt, vì một vòng phê bình thật đã cho thấy khoảng cách giữa hai
việc: deck chọn đúng dạng ở gần như mọi trang — cân đối hai phía, cột lịch sử,
football field, heatmap, bảng đầy đủ — mà vẫn bị chê là nhạt nhòa, chart xấu
và bảng không phù hợp. Lý do không nằm ở dạng. Nó nằm ở chỗ mọi chart đều là
khối tô đặc trên trắng, mọi cột cùng một màu đen, heatmap xám nâu, và bảng là
lưới zebra gần như vô hình. Đúng dạng cộng vẽ mặc định vẫn là chưa đạt.

### Bảy luật chung cho mọi chart

1. **Chart ngồi trên một bề mặt đã chọn.** Panel kem hoặc màu ngành nhạt cho
   cụm bằng chứng, theo hệ bề mặt ở SKILL.md mục 5. Chart lơ lửng trên trắng
   chỉ hợp khi cả trang là một hình duy nhất có chủ đích.
2. **Một điểm nhấn màu.** Kỳ, chuỗi hoặc lát gánh luận điểm mang màu doanh
   nghiệp hoặc màu nhấn; bối cảnh dùng bản nhạt hơn cùng hệ hoặc màu lạnh
   trung tính. Nếu người đọc không chỉ được ngay "nhìn vào đây trước" ở khổ
   thumbnail, chart chưa có điểm nhấn. Đỏ vẫn chỉ cho suy giảm và rủi ro.
3. **Nhãn trực tiếp, chú giải là phương án cuối.** Giá trị trên thanh hoặc ở
   đầu thanh, tên chuỗi ở cuối đường, % trên lát donut. Trục chỉ giữ khi nhãn
   trực tiếp không đủ, và khi đó lưới ngang rất nhạt, tối đa khoảng năm vạch.
4. **Tỷ lệ do code, gốc 0 cho mọi độ dài.** Thanh, cột, mini-bar và độ dày
   luồng đều qua một hàm thang chung. Cắt trục để phóng đại khác biệt là lỗi
   số liệu, không phải lựa chọn thẩm mỹ. Ngoại lệ duy nhất là đường xu hướng
   mà mức tuyệt đối không phải thông điệp — khi đó ghi rõ trục và không tô
   vùng xuống một gốc giả.
5. **Thang phải cho nhân vật chính sống.** Hai đại lượng lệch nhau hơn khoảng
   tám lần không chung thang cột. Tách thành hai panel chung trục thời gian,
   đổi đại lượng nhỏ thành tỷ lệ (biên, % doanh thu), hoặc chỉ số hóa về một
   năm gốc gọi tên. Trục thứ hai không nằm trong các phương án.
6. **Mốc tham chiếu có mặt khi nó quyết định cách đọc.** Giá hiện tại, hòa
   vốn, chi phí vốn, trung vị lịch sử, dải giữa chu kỳ — nét đứt có nhãn ngay
   tại đường. Chart định giá không có đường giá là chart thiếu nhân vật.
7. **Chú thích cơ chế đứng cạnh chart, không dồn hết lên đầu trang.** Một tới
   ba ghi chú ngắn tại đúng chỗ bất thường (năm đổi dấu, kỳ kế toán ngắn,
   bảo dưỡng tổng thể, đổi chính sách) biến chart thành lập luận. Ghi chú chỉ
   được nói điều có nguồn; không suy diễn nguyên nhân từ hình dạng đường.

Dự phóng gạch chéo hoặc nét đứt ở mọi dạng, không chỉ cột: vùng dự phóng của
đường có nền ấm rất nhạt và đường đứt, thanh tương lai gạch chéo, ô kịch bản
phân biệt với ô lịch sử.

### Chuẩn từng dạng

**Thanh và cột.** Bo góc nhẹ ở đầu thanh (khoảng 6–10 px trên canvas 3840),
độ dày vừa phải — thanh phình tới mức khoảng trống giữa các thanh nhỏ hơn một
phần ba độ dày là chart đang lấp panel. Giá trị ở đầu thanh, đậm cho thanh
nhấn. Xếp hạng thì sắp theo giá trị và ghi hạng khi hạng là thông điệp; thời
gian thì giữ thứ tự thời gian. Thanh chồng tối đa khoảng năm lớp, lớp gánh
luận điểm đặt ở gốc để so được qua các kỳ, tổng ghi trên đỉnh, và lớp nào mỏng
tới mức nhãn không vừa thì gộp vào "khác" có ghi rõ hoặc đổi dạng. Thanh có
vật thể ở đầu hàng (sản phẩm, nguyên liệu, cơ sở) khi vật thể đó phân biệt
được các hàng — ảnh nhỏ cùng kích thước, không phải icon.

**Đường.** Nét đủ đậm để sống ở khổ 1280 (đường chính 6–8 px, tham chiếu 4–5
px, lưới 2–3 px trên canvas 3840; xem `format-chung-linh-hoat.md`),
vùng tô dưới đường chính ở bản rất nhạt của màu chuỗi, chấm chỉ ở mốc có
nghĩa chứ không ở mọi điểm dữ liệu. Mốc sự kiện được gọi tên bằng đường dọc
mảnh cộng nhãn ngắn: đỉnh và đáy chu kỳ, sự kiện chính sách, kỳ dừng máy.
Dải tham chiếu (biên giữa chu kỳ, vùng bội số lịch sử) là nền nhạt có nhãn ở
mép. Tối đa khoảng bốn chuỗi; nhiều hơn thì tách panel nhỏ chung thang
(small multiples) thay vì một búi đường.

**Donut và cơ cấu.** Chỉ khi ít lát (khoảng sáu trở xuống) và lát nào cũng
đáng kể. Tâm donut mang số quyết định — tổng, hoặc tỷ trọng của lát gánh luận
điểm — không để trống. Lát nhấn màu doanh nghiệp, các lát còn lại cùng hệ
nhạt dần hoặc trung tính; nhãn ngoài lát kèm %, không chú giải rời. Cơ cấu
đổi theo thời gian thì thanh chồng 100% hoặc vùng chồng, không phải ba donut
cạnh nhau.

**Waterfall và cầu nối.** Cột nổi thật với đường nối mảnh giữa các cột, cột
đầu và cột cuối đậm màu doanh nghiệp, tăng và giảm phân biệt bằng màu ngữ
nghĩa cộng dấu trên nhãn. Mỗi bước ghi giá trị thay đổi, không ghi mức tích
lũy trừ hai đầu. Bước nào là ước tính hoặc phần dư thì gọi đúng tên ("khác và
làm tròn"), không giấu vào một bước nghe có vẻ cụ thể.

**Heatmap độ nhạy.** Thang màu là thang thật của palette: một họ màu đi từ
bản rất nhạt tới bản đậm bão hòa, hoặc thang hai phía quanh một mốc có nghĩa
(giá hiện tại, chi phí vốn) khi mốc đó là thông điệp. Xám, xám nâu và đen
không phải thang màu — chúng là việc bỏ kênh mã hóa. Kiểm được bằng số: đầu
đậm của thang phải có độ bão hòa nhìn thấy rõ (hiệu kênh RGB lớn nhất trừ nhỏ
nhất khoảng 30 trở lên) và hai đầu thang chênh độ sáng ít nhất khoảng 35
điểm phần trăm. Ô cơ sở đóng khung màu nhấn và gọi tên trong chú thích; ô nào
vượt mốc tham chiếu phải đọc được từ màu trước khi đọc số. Chữ trong ô đổi
sáng/tối theo độ sáng của ô để giữ tương phản 4,5:1. Ô to tới mức số lọt thỏm
giữa khoảng trống là dấu hiệu ma trận đang lấp trang: thu ma trận lại và cho
phần đất thừa cho cột "cách đọc" có số neo, hoặc thêm một ma trận thứ hai cho
cặp biến khác.

**Football field và khoảng kịch bản.** Khoảng phải là khoảng thật của phương
pháp; dấu vị trí trang trí quanh một điểm thì ghi rõ nó là dấu vị trí, hoặc
tốt hơn là bỏ và dùng điểm cộng nhãn. Thanh đủ dày và có đầu mút rõ, đường
giá hiện tại nét đứt cắt toàn bộ hình, vùng trên và dưới giá có thể khác nền
nhạt để mắt đọc được phía nào của giá. Trục không kéo xa hơn dữ liệu quá
khoảng 15% mỗi phía — hình mà mọi thanh dồn vào một phần ba giữa trang trắng
là hình chưa chọn trục. Kịch bản đứng trên panel riêng theo màu ngữ nghĩa của
từng kịch bản, không phải ba cột chữ trần dưới hình.

**Sơ đồ cân đối hai phía.** Đây là dạng dễ hỏng nhất, nên chuẩn của nó chặt
hơn. Hai phía bằng nhau về tổng chiều cao do code tính, dấu bằng ở giữa, và
mỗi khối lớn mang ba thứ: tên, giá trị kèm tỷ trọng, và một neo nhìn thấy
được — ảnh vật thể thật của khoản mục đó (kho tồn kho, nhà máy cho tài sản cố
định, sản phẩm đang chờ thu tiền cho phải thu) hoặc, khi khoản mục không có
vật thể, một dòng cơ chế ngắn ngay trong hoặc cạnh khối. Khối mỏng không chứa
được nhãn thì nhãn ra ngoài với đường dẫn mảnh, không thu nhỏ chữ. Khoản mục
gánh luận điểm (nợ vay tách khỏi phải trả người bán, tiền ròng) được nhấn bằng
màu và một ghi chú cơ chế đặt cạnh hình, vì phân biệt khái niệm đó thường là
lý do trang tồn tại. Sơ đồ ngồi trên panel, có cột hoặc dải "đọc thế nào" đi
kèm; hai chồng chữ nhật tô đặc trên trắng, không vật thể, không tỷ trọng,
không cơ chế, là chưa đạt bất kể tỷ lệ đúng tới đâu. Vật thể vẫn chịu kỷ luật
hạng mục thật: kho, cảng hay dây chuyền chỉ vẽ khi doanh nghiệp có nó.

**Scatter, ma trận, bản đồ.** Điểm doanh nghiệp lớn hơn và mang màu nhấn,
peer trung tính có nhãn; đường hồi quy chỉ khi nó có nghĩa kinh tế và ghi rõ
nó là gì. Ma trận 2×2 dùng nền nhạt theo vai trò từng ô, không bốn ô trắng
viền xám. Bản đồ có nền địa lý nhạt màu ngành, cờ và nhãn do code vẽ, và
doanh nghiệp được đánh dấu khác hẳn bối cảnh.

### "Chart khối phẳng chưa đạt" — định nghĩa và cách sửa

Một chart là khối phẳng chưa đạt khi nó có **hai trong bốn dấu hiệu** sau:

1. Hình chỉ gồm chữ nhật hoặc cột tô đặc một màu, không nhãn cơ chế, không
   mốc tham chiếu, không vật thể, không phân cấp nào ngoài độ dài.
2. Mọi phần tử cùng cường độ màu — cột đen như nhau, ô xám như nhau — nên
   không có điểm nhìn đầu tiên.
3. Chart lơ lửng trên trắng với khoảng trống chết quanh nó lớn hơn chính
   chart, hoặc ngược lại phình to để lấp panel trong khi dữ liệu chỉ có vài
   giá trị.
4. Bỏ chart đi và đọc một câu chữ thay thế, người đọc không mất thông tin nào
   đáng kể.

Cách sửa đi theo nguyên nhân, không phải "thêm màu":

| Nguyên nhân | Cách sửa |
|---|---|
| Dạng đúng nhưng vẽ mặc định | Đưa lên panel, chọn một điểm nhấn màu, nhãn trực tiếp, thêm mốc tham chiếu và ghi chú tại chỗ bất thường |
| Thang nuốt nhân vật chính | Tách panel chung trục thời gian, đổi sang biên/tỷ lệ, hoặc chỉ số hóa |
| Dữ liệu là quan hệ, không phải độ lớn | Đổi sang sơ đồ: luồng, hai phía có vật thể, cây, ma trận |
| Quá ít dữ liệu cho diện tích | Thu chart, viết phân tích sâu hơn, hoặc gộp với bằng chứng kề thành một hình giàu hơn |
| Màu bị xám hóa | Dựng lại thang từ palette theo chuẩn heatmap ở trên; bối cảnh trung tính cùng hệ chứ không đen |
| Chart lặp lại chữ đầu trang | Cắt một trong hai; chữ giữ cơ chế, chart giữ số |

### Bảng: khi nào giữ, khi nào thay, và bảng đạt trông thế nào

**Thay bảng bằng hình khi** bảng có khoảng sáu dòng trở xuống và thông điệp là
so sánh (thanh xếp hạng), khi các cột là thời gian và thông điệp là hình dạng
biến động (đường hoặc cột), khi quan hệ giữa các dòng là luồng hoặc phân rã
(sơ đồ, waterfall), hoặc khi phần lớn ô là dấu gạch vì dữ liệu chưa có — bảng
đầy dấu gạch nên tách thành phần có số thật và một ghi chú về phần chưa có,
không trình bày khoảng trống như thể nó là cấu trúc.

**Giữ bảng khi** người đọc cần tra cứu từng số để đối chiếu mô hình, khi nhiều
đơn vị khác nhau cùng xuất hiện, hoặc khi bảng là phụ lục số gốc. Khi đó bảng
là nhân vật chính của trang và phải được thiết kế như nhân vật chính:

- **Hệ nhấn ba nấc.** Hàng quyết định (doanh thu, lợi nhuận gánh luận điểm,
  tiền ròng, ROE — chọn ít thôi) đậm trên nền màu ngành nhạt; hàng thường chữ
  thường; hàng tỷ lệ dẫn xuất lùi một nấc. Tiêu đề nhóm dòng là dải màu có
  chữ, không phải một dòng chữ màu trên trắng.
- **Cột dự phóng phân biệt không thể nhầm:** nền ấm đủ đậm để thấy ở thumbnail
  cộng nét dọc phân cách tại ranh giới lịch sử/dự phóng, và nhãn F trên năm.
  Nền kem 4% gần như vô hình không tính là phân biệt.
- **Mini-bar chỉ khi hợp lệ.** Một cột mini-bar cho một chỉ tiêu qua các năm,
  hoặc một cột so các doanh nghiệp cùng đơn vị; gốc 0, thang ghi trong tiêu đề
  cột, màu theo vai trò. Không mini-bar cho cột trộn đơn vị, không mini-bar
  cho phần trăm đổi dấu, và không rải mini-bar vào mọi hàng của bảng phụ lục —
  một cột hình đặt đúng chỗ hơn mười cột trang trí.
- **Số âm, số thiếu, số đổi dấu một quy ước duy nhất**, ghi trong dòng phụ của
  trang. Ô trống vì nguồn không có khác số 0, và trang phải nói rõ.
- **Căn số theo hàng đơn vị**, đơn vị ở tiêu đề nhóm hoặc dòng phụ, không lặp
  trong từng ô. Chữ bảng không dưới chuẩn chung; bảng không vừa thì tách theo
  nhóm dòng sang trang sau hoặc cắt năm ít giá trị, không thu nhỏ.
- **Lưới xám đều là chưa đạt:** zebra chênh dưới khoảng 5% độ sáng, mọi hàng
  cùng độ đậm, viền mọi ô, không hàng nào được nhấn. Bảng đạt gần như không
  cần viền dọc; nó dùng nền nhóm, khoảng trắng giữa nhóm và một vài đường kẻ
  ngang có vai trò.

Bảng dày là ngoại lệ trắng hợp lệ duy nhất trong thân báo cáo, và ngoại lệ đó
chỉ miễn nền trang — nó không miễn hệ nhấn. Ngưỡng đo cho trang bảng nằm ở
`qa-checklist.md`.

---

## A. Cover — bìa

**Câu hỏi:** đây là báo cáo về ai, và cảm giác đầu tiên là gì?

**Luật cứng: ảnh bìa hòa trực tiếp vào background.** Ảnh tan vào nền bằng
gradient, ánh sáng, màu hoặc masking; người đọc không tìm thấy mép ảnh ở đâu
cả. Kỹ thuật cụ thể (full-bleed + scrim, masking tan một phía, khớp màu và
ánh sáng, vùng chữ an toàn, kiểm tra mép) nằm ở `visual-brief-va-bia.md`, và
code nằm ở `templates/report_common.py`. Đọc phần đó trước khi làm bất kỳ bìa
nào.

- **Ảnh đại diện ngành và doanh nghiệp này**, không phải ngành nói chung.
  Nhà máy giấy có cuộn kraft, nhà máy điện có đập hoặc tuabin, bất động sản
  có dự án và vị trí thật, ngân hàng có không gian giao dịch hoặc kiến trúc
  đô thị trừu tượng. Không dùng ảnh công nghiệp chung chung cho ngành không
  có nhà máy — bìa ngân hàng có ống khói là bìa sai ngành, dù ảnh đẹp.
- **Bất đối xứng có chiều sâu:** tiền cảnh lớn, trung cảnh, hậu cảnh lùi xa;
  chủ thể lệch khỏi tâm để chừa vùng chữ. Ảnh phẳng, chụp thẳng, chủ thể ở
  giữa thì không có chỗ nào đặt chữ mà không đè lên nó.
- **Phân cấp chữ rõ và ít:** logo đơn vị phát hành, loại tài liệu, tên doanh
  nghiệp lớn nhất trang, mã và sàn, khuyến nghị hoặc một câu luận điểm, ngày
  phát hành. Hết. Khuyến nghị phải đọc được từ xa — nó là thông tin duy nhất
  người đọc mang theo từ bìa, nên đừng thu nó thành chú thích.
- **Hạn chế tối đa chữ.** Không bảng, không đoạn dài, không cụm KPI, không
  vùng giá kèm giải thích. Một dải neo duy nhất chấp nhận được khi người dùng
  muốn; bốn cụm KPI thì không. Bìa không phải trang tóm tắt.
- Mã cổ phiếu đặt bằng typography, không cần viên pill sáng nhất trang tranh
  chú ý với tên doanh nghiệp.
- Thoáng có chủ đích khác thoáng do hết nội dung. Nếu nửa trang là nền phẳng
  trống, cho ảnh chiếm thêm đất và tan xa hơn, hoặc hạ cụm tiêu đề xuống để
  cân trang. Đừng lấp bằng số.

**Lỗi cấm:** khung ảnh dán lên nền phẳng; mép cắt cứng thẳng đứng; bo góc ảnh
bìa; ảnh một nửa, nền một nửa với đường ranh giới nhìn thấy được; chữ đè lên
vùng ảnh sáng tối lẫn lộn; thiếu ngày phát hành; lỗi dấu câu — trên bìa ít chữ,
một khoảng trắng thừa trước dấu chấm lộ hơn bất kỳ trang nào khác.

## B. Executive Summary — tóm tắt quyết định

**Câu hỏi:** quyết định là gì, dựa trên vài số nào, điều kiện nào làm nó đổi?
**Chuẩn: nắm cốt lõi trong 30 giây.** Nếu người đọc phải đọc hết đoạn văn mới
biết khuyến nghị, trang này đã hỏng dù nội dung đầy đủ.

- **Quan điểm ngay đầu trang**, bằng typography lớn, không giấu trong đoạn.
- **KPI và định giá nổi bật:** vài số neo thật lớn, một thang giá hoặc thang
  kịch bản nhìn một cái là thấy vị trí giá hiện tại. Số neo chọn theo Sector
  Profile, không phải bộ KPI chung.
- **Luận điểm** ba tới bốn ý, mỗi ý một dòng kết luận kèm một con số chứng
  minh. Không diễn giải phụ — người đọc gặp lại nó ở các trang sau.
- **Catalyst, rủi ro và điều kiện kiểm chứng** có mặt ngay ở đây, ngắn. Tóm
  tắt chỉ có mặt tốt là tờ rơi.
- **Biểu đồ giá** khi nó nói điều gì (giá đang ở đâu so với vùng giá trị, thanh
  khoản có đủ không); bỏ khi nó chỉ là trang trí theo thói quen.
- Thông tin cơ bản (sàn, vốn hóa, thanh khoản, room) là cột phụ nhỏ, không
  phải nhân vật chính.

Khi người dùng yêu cầu một trang quyết định đầy đủ hơn mức 30 giây cho phép,
chia tóm tắt thành hai trang thay vì thu nhỏ chữ. Lỗi thường gặp nhất là đối
xử với trang tóm tắt như trang phân tích chi tiết, badge và thẻ nổi khắp nơi.

Khi luận điểm xoay quanh một quá trình vật chất — mở rộng công suất, xây dự
án, chuyển đổi mô hình — dùng **Mẫu 4, tóm tắt luận điểm dạng quá trình** trong
`mau-truc-quan-anh-va-luan-diem.md`: cột trái là chuỗi nhân quả dọc ba hàng có
minh họa đúng trạng thái thật (cũ → mới, công trường đang xây, hiệu quả đặt
cạnh chi phí vốn), cột phải giữ bảng dự phóng rút gọn và kết quả từng phương
pháp định giá kèm dòng lưu ý phạm vi. Luận điểm không có quá trình vật chất
thì giữ ba hàng nhân quả nhưng thay ảnh bằng số neo, đừng ép ảnh trang trí.

## C. Company Overview — tổng quan doanh nghiệp

**Câu hỏi:** doanh nghiệp kinh doanh gì, quy mô ra sao, đứng ở vị thế nào?

- Ảnh hoạt động thật hoặc minh họa đúng cơ sở, đủ lớn để là nhân vật chính
  cùng với KPI — không phải khối chữ nhật nhỏ đóng khung ở góc.
- KPI **đặc trưng ngành** từ Sector Profile: công suất với nhà sản xuất, tổng
  tài sản và mạng lưới với ngân hàng, quỹ đất với bất động sản, thị phần môi
  giới với công ty chứng khoán.
- Ba ý: kinh doanh gì, quy mô, vị thế. Mỗi ý một hai dòng có số.
- Không văn bản dài kiểu giới thiệu công ty trên website. Lịch sử có trang
  riêng (D), cơ cấu có trang riêng (E); đừng nén cả hai vào chân trang này.
- Khi tài sản nằm trong một cụm và vị trí cạnh nhau là một phần của luận
  điểm, trang này (hoặc trang ngay sau nó) dùng **Mẫu 1, cụm tài sản
  isometric + định lượng bên** trong `mau-truc-quan-anh-va-luan-diem.md`:
  chấm đánh số tại hạng mục, thanh quy mô theo tỷ lệ ở cột bên, chuỗi đọc
  "vì sao đặt cạnh nhau lại có giá trị" với bước cuối là mặt trái, rồi dải
  "đọc cụm này thế nào". Tài sản rải nhiều địa điểm thì bản đồ mới là hình
  đúng.

## D. History — lịch sử hình thành

**Hình bắt buộc ưu tiên: timeline.** Không chỉ bullet, không bảng năm–sự kiện
nếu timeline làm được.

- Trục thời gian có trình tự thật; khoảng cách theo năm khi có thể. Doanh
  nghiệp hơn 30 năm với mốc dồn về cuối thì được nén trục, nhưng ghi năm rõ
  trên từng mốc và đừng để khoảng cách gợi ý sai về thời gian.
- Chỉ giữ mốc **ảnh hưởng quy mô, năng lực hoặc mô hình kinh doanh**: thành
  lập, nhà máy/dự án đổi quy mô, niêm yết, M&A, đổi mô hình, khủng hoảng đã
  qua. Mỗi mốc gồm năm + sự kiện + ý nghĩa của mốc. Mốc không nói được nó đổi
  điều gì thì cắt.
- **Ảnh tại mốc quan trọng** — cơ sở theo giai đoạn, sản phẩm thời kỳ, dự án
  khi khởi công. Ảnh tư liệu thật thắng ảnh tạo.
- Ngang, dọc hay phân tầng tùy số sự kiện: dưới tám mốc thì ngang một trục;
  nhiều hơn thì phân tầng theo giai đoạn chiến lược, mỗi tầng một tên giai
  đoạn ("xây nền", "mở rộng công suất", "tích hợp chuỗi").

**Lỗi:** timeline không trục, mốc cách đều bất kể năm; bịa mốc hay thành tích
chưa kiểm chứng bằng tài liệu chính thức; ép ba mươi năm vào dải chân của
trang khác với chữ không đọc nổi.

## E. Corporate Structure — cơ cấu doanh nghiệp

**Hình bắt buộc ưu tiên: org chart / ownership tree.** Không dùng biểu đồ cột
hay thẻ xếp cạnh nhau thay thế.

- Công ty mẹ trên cùng; công ty con, liên kết và khoản đầu tư theo cấp thật.
- **Tỷ lệ sở hữu ghi trên đường nối**, không giấu trong hộp. Đường nối không
  có tỷ lệ là đường nối chưa xong.
- Trực tiếp khác gián tiếp; công ty con (nét liền) khác liên kết (nét đứt) —
  phân biệt bằng nét, không chỉ bằng màu.
- **Phân biệt sở hữu với luồng hàng/tiền.** Org chart trả lời "ai sở hữu ai";
  luồng nội bộ thuộc về trang G. Nếu cần cả hai trên một trang, dùng hai loại
  mũi tên khác hẳn nhau và ghi chú rõ, hoặc tách trang.
- Mỗi nút có vai trò một dòng và, khi nút là cơ sở sản xuất thật, một ảnh nhỏ
  của cơ sở đó. Nút không hoạt động thì nói thẳng.
- Hàm ý ở chân trang: lợi ích cổ đông không kiểm soát nằm ở đâu, rủi ro bảo
  lãnh chéo, tầng nào gánh nợ.

Khi luồng nội bộ chính là lý do cơ cấu tồn tại, hai câu hỏi được phép chung
một trang theo **Mẫu 2, cơ cấu sở hữu kèm luồng vận hành hai tầng** trong
`mau-truc-quan-anh-va-luan-diem.md`: org chart có ảnh cơ sở từng đơn vị ở tầng
trên, luồng Đầu vào → Sản xuất → các kênh đầu ra → Hợp nhất với ảnh vật thể
thật ở tầng dưới, dải ý nghĩa một câu hai vế ở cuối. Điều kiện cứng của mẫu
này là hai loại mũi tên không bao giờ giống nhau, chú giải nằm ngay dưới tiêu
đề, và hộp hợp nhất kèm lưu ý mẫu số phải có mặt. Org chart tự nó đã cần cả
trang thì tách E và G như thường.

**Lỗi:** gộp con và liên kết; org chart chỉ được nửa trang trong khi nửa còn
lại là biểu đồ không thuộc câu hỏi sở hữu; hộp giống hệt nhau cho đơn vị
chênh nhau mười lần về quy mô mà không ghi quy mô.

## F. Shareholder — cơ cấu cổ đông

**Câu hỏi:** ai nắm quyền, và cổ phiếu có giao dịch được không?

- Donut, thanh chồng hoặc xếp hạng ngang tùy số cổ đông; donut chỉ khi ít lát
  và lát nào cũng đáng kể.
- Chỉ rõ cổ đông kiểm soát, nhóm liên quan, nước ngoài và room còn lại, free
  float thật (khác phần không phải cổ đông lớn).
- Sơ đồ sở hữu khi cấu trúc phức tạp — cổ đông qua nhiều tầng, sở hữu chéo.
- **Hàm ý quản trị và thanh khoản là nửa còn lại của trang:** mức tập trung
  quyền, lịch sử pha loãng/cổ tức, khối lượng giao dịch và chi phí tác động
  khi mua vị thế có ý nghĩa. Donut một mình không trả lời câu hỏi của trang.
- Ghi ngày chốt danh sách; cơ cấu cổ đông không có ngày là số không dùng được.

## G. Business Model & Value Chain — mô hình kinh doanh

**Hình bắt buộc ưu tiên: sơ đồ quy trình.**
Đầu vào → sản xuất/dịch vụ → sản phẩm → kênh phân phối → khách hàng → doanh
thu/chi phí/lợi nhuận. Biên sinh ra ở khâu nào phải nhìn thấy được trên sơ đồ.

- **Sản xuất:** ảnh nguyên liệu, nhà máy, máy móc, sản phẩm, logistics ở từng
  nút; công suất và tỷ trọng trên nút; mũi tên phân biệt màu luồng nội bộ với
  bán ra ngoài; biên từng khâu ở chân hoặc trên nút.
- **Ngân hàng, chứng khoán, dịch vụ:** trực quan hóa dòng vốn, khách hàng, cấu
  trúc sản phẩm và cơ chế doanh thu thay vì nhà máy. Ngân hàng là huy động →
  phân bổ vốn → tín dụng/dịch vụ → thu nhập lãi và phí, với chi phí vốn và dự
  phòng là hai van rò rỉ. Doanh nghiệp dịch vụ theo dự án thì luồng là vòng
  đời dự án: chuẩn bị → thiết kế → giám sát → vận hành.
- Cái bẫy mẫu số của ngành (tỷ lệ tự chủ tính trên nhu cầu khác tỷ lệ chuyển
  nội bộ tính trên sản lượng) giải thích ngay trên trang, ở cột bên.
- **Bài kiểm tra:** bỏ một khối đi mà các khối còn lại không mất nghĩa thì đó
  là thẻ xếp cạnh nhau, chưa phải sơ đồ luồng. Một bản tổng quan thật từng bị
  chê đúng vì lý do này, và bản sơ đồ luồng thay thế trở thành chuẩn cho các
  trang sau.
- Sơ đồ luồng một mình mới là lớp 1 của hợp đồng ba lớp. Thêm chuỗi đọc đánh
  số khi cơ chế theo thứ tự không tự hiện trên sơ đồ, và dải ý nghĩa nói luồng
  này chạm biên, dòng tiền hay rủi ro ra sao kèm mặt trái của nó — quy tắc ở
  `mau-truc-quan-anh-va-luan-diem.md`. Tỷ trọng trên mọi kênh ghi rõ mẫu số
  ngay tại chỗ.

## H. Standard Analytical — trang phân tích chuẩn

Mặc định của thân báo cáo, không phải luật cho mọi loại.

**Cấu trúc:** header + tiêu đề luận điểm, **phân tích văn bản ở trên, hai biểu
đồ hoặc vùng bằng chứng bổ trợ ở dưới**, nguồn cuối trang. Văn bản giải thích
ý nghĩa của hai biểu đồ — cơ chế và hàm ý — chứ không liệt kê lại số trong
chúng.

- **Hai vùng bằng chứng trả lời hai mặt khác nhau của cùng câu hỏi:** mức độ +
  nguyên nhân, quá khứ + dự phóng, doanh nghiệp + mặt bằng ngành, cơ sở + độ
  nhạy, lợi nhuận kế toán + dòng tiền, kết quả + giả định. Cặp thật thường là
  biểu đồ + bảng bóc tách, không chỉ hai biểu đồ. Nếu vùng thứ hai chỉ vẽ lại
  vùng thứ nhất bằng dạng khác, bỏ nó và viết phân tích sâu hơn.
- Cặp kinh điển theo ngành: doanh thu + biên; sản lượng + giá bán; công suất +
  hiệu suất sử dụng; NIM + chi phí vốn; tăng trưởng tín dụng + nợ xấu; presales
  + bàn giao; crack spread + sản lượng chế biến.
- **Tỷ lệ 50:50, 60:40 hay 70:30 tùy trọng lượng.** Bảng năm dòng không được
  nửa trang ngang với biểu đồ chính. Đây là quyết định phải làm từng trang,
  và là chỗ khuôn cứng sinh ra nếu bạn lười.
- Đi đủ Claim–Evidence–Mechanism–Implication (mục 8 của SKILL.md).
- **Bề mặt phân biệt lời bình với bằng chứng.** Chữ đầu trang ngồi trên nền
  trang (kem hoặc màu ngành rất nhạt), mỗi vùng bằng chứng là một panel riêng,
  và số neo có bề mặt của nó — cột đậm, dải, hoặc ảnh tràn mép. Trang H là
  loại hay trôi về trắng nhất vì nó lặp lại nhiều nhất; nếu bản đồ bề mặt cho
  thấy bốn trang H liên tiếp cùng nền và cùng tỷ lệ chia, đổi bề mặt và tỷ lệ
  trước khi vẽ, không chờ contact sheet.

**Khi nào phá mặc định:** một sơ đồ luồng/org chart/timeline lớn chiếm trọn
trang; bảng tài chính toàn trang; waterfall hay football field cần toàn chiều
rộng; ba mặt của cùng biến động xứng đáng ba hình nhỏ; trang chuyển chương.
Phá có chủ đích và nói được vì sao.

**Lỗi:** biểu đồ ở trên, chữ kết luận sáo rỗng ở dưới; khối kết luận đậm cuối
mọi trang (tối đa một phần ba số trang); thanh tiêu đề đậm trên mọi panel làm
mọi bằng chứng trông quan trọng ngang nhau; câu diễn giải nói lại đúng điều
biểu đồ đã cho thấy.

## I. Industry Landscape — bức tranh ngành

**Câu hỏi:** sóng lớn nào đang nâng hoặc dìm doanh nghiệp, và nó đứng đâu
trong sóng đó? Trang ngành không kết luận về vị trí của doanh nghiệp là trang
ngành thừa.

- Hình chọn theo dữ liệu: bản đồ phân bố và thương mại, thị phần, cân đối cung
  cầu, chuỗi giá trị ngành, xếp hạng công suất/quy mô, ma trận cạnh tranh,
  tăng trưởng thị trường theo phân khúc, scatter quy mô × hiệu quả.
- So sánh quốc gia thì cờ vẽ bằng code; chuỗi thời gian dài đánh dấu chu kỳ;
  chính sách có ngày hiệu lực.
- Phân biệt rõ dữ liệu lịch sử với dự phóng ngành, và ghi nguồn từng bộ số —
  trang ngành là nơi hai nguồn kim ngạch hay bị trộn nhất.

**Lỗi:** bịa thị phần để có donut; so công suất thiết kế của mình với sản
lượng của đối thủ; gán chênh lệch cung cầu ngành thành đơn hàng của doanh
nghiệp; SWOT sáu thẻ giống hệt nhau không bằng chứng số; hai trục khác tỷ lệ
trên cùng hình.

## J. Project — dự án

**Câu hỏi:** dự án có tạo giá trị không, và điều gì làm nó trễ hoặc đội vốn?

Trang dự án đầy đủ có: timeline triển khai với mốc pháp lý–khởi công–lắp đặt–
chạy thử–vận hành; tổng vốn và cấu trúc tài trợ; công suất hoặc quy mô; tiến
độ giải ngân so với kế hoạch; đường tăng tải sau vận hành; dòng tiền kỳ vọng;
hiệu quả (IRR, thời gian hoàn vốn, lợi nhuận tăng thêm ở công suất ổn định);
rủi ro thực hiện và hệ quả của chậm một năm.

- **Ảnh dự án là bắt buộc khi có dự án vật chất**, đúng trạng thái thật: đang
  xây thì có cần cẩu và kết cấu dở dang. Kèm sơ đồ công suất trước/sau, thanh
  tiến độ và biểu đồ tài chính của dự án.
- Tiến độ giải ngân khác tỷ lệ hoàn thành vật chất; chi phí xây dựng dở dang
  không phải phần trăm hoàn thành. Nói rõ đang dùng thước nào.
- Kịch bản chậm tiến độ định lượng được thì định lượng: chậm mười hai tháng
  đẩy doanh thu và lãi vay vốn hóa đi đâu.
- Dự án lớn xứng đáng hai ba trang (vật chất và tiến độ; tài trợ và dòng tiền;
  hiệu quả và rủi ro) thay vì một trang danh sách mốc.

**Lỗi:** hai danh sách mốc trong panel, không ảnh, không thanh tiến độ — dạng
trang dự án yếu nhất và phổ biến nhất.

## K. Financial Performance — kết quả tài chính

**Câu hỏi:** số gốc nói gì khi đọc kỹ? Hình chọn theo câu hỏi con, không biểu
đồ cột máy móc cho mọi thứ:

| Câu hỏi con | Hình |
|---|---|
| Xu hướng và chu kỳ | Đường, đánh dấu đỉnh/đáy chu kỳ |
| So kỳ, tăng trưởng | Cột so kỳ kèm % trên cột |
| Lợi nhuận đổi vì đâu | Waterfall nổi / cầu nối lợi nhuận |
| Cơ cấu doanh thu, chi phí | Thanh chồng hoặc vùng chồng |
| Biên qua các kỳ | Đường biên, dải biên lịch sử |
| ROE đến từ đâu | DuPont: biên × vòng quay × đòn bẩy |
| Tiền đi đâu | Cash flow bridge: CFO → CAPEX → nợ → cổ tức |
| Bảng số gốc | Bảng là nhân vật chính, nhấn dòng quan trọng |

- Bảng toàn trang là lựa chọn hợp lệ, với hệ nhấn ba nấc trong mục "Chuẩn
  chart và bảng editorial": hàng quyết định đậm trên màu ngành nhạt, dải màu
  cho nhóm dòng, cột dự phóng nền ấm thấy được ở thumbnail cộng nét ranh giới,
  đơn vị rõ, số âm nhất quán một kiểu. Kèm biểu đồ nhỏ chỉ khi nó chỉ ra điều
  bảng khó thấy. Bảng mà gần nửa số ô là dấu gạch thì tách phần có số thật ra
  trước khi trình bày.
- Trang cân đối và đòn bẩy dùng sơ đồ hai phía có vật thể và ghi chú cơ chế
  theo chuẩn ở trên, không dùng hai chồng khối phẳng. Trang lịch sử kết quả
  kiểm thang trước: doanh thu và lợi nhuận lệch cấp thì tách panel hoặc đưa
  lợi nhuận thành biên, và năm đổi dấu được gọi tên trên hình.
- Cập nhật quý sống bằng so sánh cùng kỳ và mức hoàn thành dự phóng năm, không
  phải chuỗi mười năm.

**Lỗi:** cầu nối vẽ thành cột cùng nền; thu nhỏ chữ để nhồi cột; trộn đơn vị;
làm tròn mất dấu vết đối chiếu mô hình; cột cho xu hướng mười năm khi đường cho
thấy chu kỳ rõ hơn.

## L. Valuation — định giá

**Câu hỏi:** giá trị nằm đâu, giả định nào gánh kết quả, thị trường đang ngầm
định gì?

- **Football field** là hình mở đầu tự nhiên khi có nhiều phương pháp: mỗi
  phương pháp một khoảng, đường giá hiện tại nét đứt cắt qua. Khoảng phải là
  khoảng thật của phương pháp đó, không phải khoảng trang trí quanh một điểm.
- DCF bridge (hiện hữu + dự án − nợ ròng ± tài sản tài chính), sensitivity
  heatmap tô nhiệt thật với ô cơ sở đánh dấu rõ, scenario matrix, dải bội số
  lịch sử có trung bình, bảng peer, cầu EPS × P/E, reverse DCF hoặc implied
  expectation.
- **Phân biệt thực tế / giả định / dự phóng / kết quả** bằng màu và nét, và ghi
  rõ phần nào là gì. Nói thẳng phần giá trị đến từ sau kỳ dự phóng tường minh
  nếu nó lớn.
- Phương pháp theo Sector Profile: doanh nghiệp dịch vụ ít tài sản thường đi
  bội số và EPS; ngân hàng đi P/B–ROE và mô hình lợi nhuận thặng dư; bất động
  sản đi RNAV từng dự án. Đừng bê football field DCF sang chỉ vì báo cáo trước
  có.

**Lỗi:** bình quân kịch bản thành giá mục tiêu khi brief cấm; giấu WACC và tăng
trưởng dài hạn; trục giá trị cắt làm khoảng trông hẹp hơn thật; EPS và giá trị
mỗi cổ phiếu trên cùng thang cột; ma trận độ nhạy không tô nhiệt và không đánh
dấu ô cơ sở. Thêm ba lỗi bề mặt hay gặp ở loại này nhất: football field là vài
viên thanh mỏng lơ lửng giữa trang trắng vì trục kéo xa hơn dữ liệu; heatmap
xám nâu đạt tỷ lệ trắng nhưng không mã hóa gì bằng màu; ba kịch bản là ba cột
chữ trần không panel, nên trang định giá — trang người đọc nhớ nhất — lại là
trang nhạt nhất deck. Chuẩn sửa nằm trong mục "Chuẩn chart và bảng editorial".

## M. Risk & Monitoring — rủi ro và theo dõi

**Câu hỏi:** điều gì làm luận điểm sai, và tôi sẽ thấy nó ở đâu trước?

- Hình: risk matrix (tác động × khả năng, định tính nếu không có xác suất
  thật), dashboard theo dõi, trigger card, cây quyết định, monitoring
  framework theo lịch công bố.
- **Mỗi rủi ro có bốn trường khi định lượng được:** chỉ tiêu theo dõi, ngưỡng
  cảnh báo, nguồn và tần suất kiểm tra, hàm ý cho luận điểm nếu ngưỡng bị chạm
  (định giá lại, giảm vị thế, chờ bằng chứng). Ngưỡng lớn bằng typography;
  trigger card không có nguồn theo dõi là thẻ trang trí.
- Dải hành động theo giá đi cùng ngưỡng rủi ro: giá nào thì tăng nhịp, giá nào
  thì dừng, và điều kiện nào buộc định giá lại bất kể giá.
- Lịch mốc kiểm chứng trong mười hai tháng tới: kết quả quý, mốc dự án, chính
  sách, đáo hạn nợ.

**Lỗi:** bịa xác suất và thang điểm; rủi ro chung chung không gắn với dòng số
nào trong mô hình; trang rủi ro bỏ trống một phần ba dưới trong khi lịch kiểm
chứng chưa có mặt.

---

## Các loại phụ, chỉ thấy khi xem báo cáo thật

- **Mục lục:** một cột dọc trang trọng — số chương, tên chương đậm, một dòng mô
  tả, số trang lớn căn phải, đường kẻ mảnh; có thể kèm dải ảnh chất liệu ngành
  ở mép, hòa vào nền như bìa. Không lưới thẻ, không icon trong vòng tròn, không
  dấu gạch ngang cho hàng không số. Dựng từ tiêu đề thật sau khi thứ tự đã chốt,
  và số trang phải khớp số in thật. Báo cáo dài khoảng 35 trang trở lên, hoặc
  nhiều mục con tới mức một cột phải thu nhỏ chữ, thì chuyển sang **Mẫu 5, mục
  lục ba cột** trong `mau-truc-quan-anh-va-luan-diem.md`, với dải lộ trình lập
  luận một câu ở cuối trang.
- **Trang phân chương:** số chương khổng lồ, tên chương serif, một ảnh tràn
  nửa trang hoặc toàn trang có scrim, gần như không chữ khác. Báo cáo trên 40
  trang nên có; nó là chỗ nghỉ mắt hợp pháp.
- **Danh mục dự án / backlog:** bảng dự án tiêu biểu theo lĩnh vực với quy mô,
  vai trò của doanh nghiệp, tình trạng; kèm số đếm theo lĩnh vực. Đây là bằng
  chứng năng lực của doanh nghiệp dịch vụ, tương đương trang công suất nhà máy
  ở doanh nghiệp sản xuất.
- **SWOT mở rộng:** một trang tổng 2×2 rồi mỗi góc một trang có biểu đồ chứng
  minh, thay vì bốn thẻ chữ. Hợp khi SWOT là xương sống luận điểm. Trang tổng
  đó dùng **Mẫu 3, SWOT 2×2 quanh chủ thể trung tâm** trong
  `mau-truc-quan-anh-va-luan-diem.md`: mỗi ô ba luận điểm gắn tác động kinh tế,
  ảnh chất liệu nhỏ từng ô, chủ thể của luận điểm ở giao điểm bốn ô, và dải
  "đọc bốn ô này cùng nhau" nói tương tác giữa các ô. Không đủ bằng chứng cho
  cả bốn ô thì không bịa cho đủ 2×2 — chuyển sang trang vị thế bằng biểu đồ.
- **Cập nhật quý:** kết quả lũy kế so cùng kỳ, cầu nối lợi nhuận, mức hoàn
  thành dự phóng năm, điều gì đổi trong luận điểm.
- **Trang ngành trong outlook:** hai cột phân tích, bảng doanh nghiệp tiêu biểu
  với động lực riêng từng mã, một biểu đồ ngành. Không khuyến nghị từng mã ở
  đây nếu báo cáo không làm vậy.
- **Kịch bản chỉ số thị trường:** ba mốc chỉ số kèm giả định lợi nhuận và bội
  số của từng mốc, lịch mốc sự kiện trong năm.
- **Phụ lục / công bố / liên hệ:** tối giản, chữ thuần, đúng chuẩn pháp lý.
  Không trang trí, không dấu chứng nhận giả, thang khuyến nghị giữ đúng tính
  định tính của bản gốc.

## Nhịp của cả deck

Xếp loại xong thì nhìn cả danh sách: có trang nghỉ nào không, ảnh còn xuất
hiện sau phần giới thiệu không, bao nhiêu trang H liên tiếp dùng cùng tỷ lệ
chia? Ngưỡng phân bố nằm ở `qa-checklist.md` và là số, không phải lời khuyên: không quá 3 trang nội dung liên tiếp thiếu hình mang thông tin, ít nhất 40% trang nội dung có hình, mỗi chương từ 4 trang có ít nhất một, một asset tối đa hai lần. Vật thể của từng loại: H có cơ chế vật chất đứng sau biến động và chú thích sự kiện trên đường giá; K có tồn kho, sản phẩm, xây dựng dở dang, bảo dưỡng và nhu cầu cạnh tranh cùng một khoản tiền; M có hạng mục của từng thẻ rủi ro vật chất, còn rủi ro pháp lý giữ chữ kèm thanh ngưỡng; L thường không có, vì kịch bản khác nhau ở biên và WACC chứ không khác ở hình dạng nhà máy — sơ đồ trong/ngoài mô hình là hình đúng của loại này, không phải ảnh nhà máy hoàn thành.
cho trang đầu tiên cần hình.

## Phần đầu bắt buộc có hai trang riêng: tóm tắt và luận điểm đầu tư

1. **Tóm tắt nội dung/khuyến nghị** là tổng hợp nắm trong 30 giây: quan điểm, KPI, định giá, quá trình hoặc trạng thái doanh nghiệp.
2. **Luận điểm đầu tư** là lập luận ngay sau đó: vì sao cổ phiếu đáng quan tâm hoặc chưa, 3–4 trụ luận điểm mỗi trụ có bằng chứng số và cơ chế, điều thị trường đang định giá sai hoặc chưa phản ánh, catalyst viết như động lực sắp tới.

Trang luận điểm không lặp KPI của tóm tắt dưới dạng khác. Khi pipeline không có khuyến nghị của chuyên gia, luận điểm phải nói rõ giới hạn mô hình và đi kèm điều kiện kiểm chứng/sai thay vì tự đưa mua/bán. Thiếu dữ liệu có nguồn cho luận điểm thì ghi lý do bỏ trang, không bịa lập luận từ KPI.

### Giọng văn luận điểm: tích cực dứt khoát, rủi ro tách riêng

Mặc định trang luận điểm viết theo hướng tích cực dứt khoát: khẳng định rõ vì sao là cơ hội, mỗi trụ là câu khẳng định có bằng chứng số và cơ chế, không nước đôi ("có thể nhưng...", "cần theo dõi thêm"). Rủi ro, yếu tố bất lợi và điều kiện làm luận điểm sai nằm ở phần rủi ro riêng, không pha vào luận điểm. Ranh giới trung thực không đổi: số không bịa, giả định ở trang định giá, giới hạn mô hình ở trang định giá/công bố — giới hạn không bị giấu khỏi báo cáo, chúng chỉ không nằm trong trang luận điểm. Khi người dùng chỉ định quan điểm khác cho một mã cụ thể (ví dụ THEO DÕI), luận điểm theo quan điểm đó.
