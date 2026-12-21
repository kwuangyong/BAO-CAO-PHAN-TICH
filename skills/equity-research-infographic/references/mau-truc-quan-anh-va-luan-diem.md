# Mẫu trực quan: ảnh mang thông tin + chuỗi đọc + dải ý nghĩa

File này đúc kết một họ trang mà biểu đồ thuần làm không tới: trang về **tài
sản, cấu trúc, quy trình và vị thế**, nơi người đọc cần *thấy* đối tượng nằm ở
đâu và nối với nhau ra sao trước khi tin một con số. Năm dạng trang làm mẫu ở
đây — cụm tài sản isometric, cơ cấu sở hữu kèm luồng vận hành, SWOT quanh chủ
thể trung tâm, tóm tắt luận điểm dạng quá trình, mục lục báo cáo dài — trông
khác nhau hoàn toàn, nhưng chạy chung một hợp đồng ba lớp. Học hợp đồng trước,
rồi mới học từng mẫu. Mọi ví dụ trong file này đều generic ("nhà máy chính",
"dự án mở rộng", "đơn vị hạ nguồn") và mọi con số đều là số giả định.

## Hợp đồng ba lớp

Một trang thuộc họ này chỉ đạt khi đủ ba lớp, và mỗi lớp làm đúng việc của nó:

| Lớp | Trả lời | Nằm ở đâu |
|---|---|---|
| 1. Ảnh mang thông tin | Đối tượng là gì, nằm đâu, nối với cái gì, đang ở trạng thái nào? | Vùng hình chính |
| 2. Chuỗi đọc đánh số | Cơ chế chạy theo thứ tự nào? Vì sao cách sắp xếp này tạo giá trị? | Giữa trang, ngay dưới hình |
| 3. Dải "đọc thế nào / ý nghĩa" | Thì sao cho doanh thu, biên, dòng tiền, rủi ro? Mặt trái là gì? | Cuối trang, trên dòng nguồn |

Ba lớp này chính là Claim–Evidence–Mechanism–Implication hiện hình: tiêu đề
là Claim, ảnh kèm số định lượng là Evidence, chuỗi bước là Mechanism, dải
cuối là Implication. Thiếu lớp 2, trang thành ảnh đẹp kèm chú thích. Thiếu
lớp 3, trang mô tả đúng doanh nghiệp nhưng không nói được nhà đầu tư phải
nghĩ gì. Thừa cả hai trên một trang mà biểu đồ đã nói hết thì lại là nhồi —
xem mục "Khi nào không dùng" ở cuối file.

**Bài kiểm tra nhanh cho từng lớp:**

- Che ảnh đi: người đọc có mất thông tin thật không (vị trí tương đối, trạng
  thái xây dựng, vật thể từng khâu)? Không mất gì thì ảnh là trang trí.
- Đọc riêng chuỗi bước, bỏ phần còn lại: nó có thành một lập luận nhân quả
  liền mạch không, hay là bốn thẻ độc lập tình cờ đứng cạnh nhau?
- Đọc riêng dải cuối: nó có nói điều mà biểu đồ và ảnh chưa nói không? Dải
  chỉ diễn đạt lại số đã vẽ là dải phải viết lại hoặc cắt.

---

## Lớp 1 — Ảnh mang thông tin

### Năm loại asset và việc của chúng

| Asset | Việc nó làm | Không được làm |
|---|---|---|
| Isometric cụm tài sản, chú thích đánh số | Cho thấy các hạng mục nằm cạnh nhau thế nào, cái nào đang chạy, cái nào đang xây | Giả làm mặt bằng đo đạc hay bằng chứng tiến độ |
| Ảnh vật thể thật từng nút chuỗi giá trị | Neo mỗi khâu vào một vật nhìn thấy được: nguyên liệu vào, bán thành phẩm, thành phẩm, kho | Icon chung chung, ảnh kho ảnh không đúng ngành |
| Ảnh từng đơn vị trong org chart | Phân biệt đơn vị sản xuất thật với đơn vị nắm giữ; cho cảm giác quy mô tương đối | Làm mọi đơn vị trông to bằng nhau khi quy mô chênh mười lần |
| Ảnh chất liệu nhỏ từng ô ma trận (SWOT) | Gán cho mỗi ô một chất liệu của ngành để mắt nhớ vị trí ô | Chiếm đất của chữ, hoặc bốn ảnh giống hệt nhau |
| Minh họa quá trình (cũ → mới, đang xây) cạnh KPI | Biến một bước nhảy công suất hay một khoản đầu tư thành cảnh nhìn thấy được | Vẽ dự án đang xây như đã hoàn thành; ngụ ý tỷ lệ quy mô chính xác |

### Visual Brief bổ sung cho từng loại

Brief mười trường trong `visual-brief-va-bia.md` vẫn áp dụng. Các loại trên
cần thêm trường riêng, viết **trước khi tạo ảnh**, vì chú thích và chuỗi đọc
sẽ bám vào bố cục của ảnh:

- **Isometric cụm tài sản:** liệt kê hạng mục theo đúng thứ tự sẽ đánh số
  (thường là thứ tự dòng chảy: điểm nhận nguyên liệu → nhà máy chính → đơn vị
  hạ nguồn → dự án đang xây), vị trí tương đối mong muốn của từng hạng mục,
  trạng thái thật của từng hạng mục (đang chạy thì có xe, hàng, người; đang
  xây thì cần cẩu, kết cấu dở dang, bãi vật tư), góc ba phần tư đủ cao để
  không hạng mục nào che hạng mục khác, và khoảng trống quanh từng hạng mục
  để đặt chấm đánh số mà không đè lên chi tiết quan trọng. Yêu cầu các khối
  nhà tách nhau rõ; isometric mà mọi thứ dính thành một khối thì không đánh
  số được.
- **Ảnh vật thể từng nút:** một vật duy nhất mỗi ảnh, nền yên, cùng hướng
  sáng và cùng nhiệt độ màu cho cả chuỗi, tỷ lệ khung giống nhau. Chuỗi mà
  mỗi nút một phong cách ảnh trông như cắt từ bốn tài liệu khác nhau.
- **Ảnh đơn vị trong org chart:** cùng góc máy và cùng độ cao máy cho mọi đơn
  vị, để khác biệt nhìn thấy được là khác biệt của cơ sở chứ không phải của
  máy ảnh. Đơn vị không có cơ sở vật chất (công ty nắm giữ, văn phòng) thì
  không bịa nhà máy cho nó — để nút đó chỉ có chữ, và sự vắng mặt của ảnh tự
  nó đã là thông tin.
- **Ảnh chất liệu từng ô:** macro chất liệu thật của ngành, cắt nhỏ ở góc ô,
  đủ tối hoặc đủ nhạt để không tranh với chữ. Bốn chất liệu phải phân biệt
  được ở khổ thumbnail.
- **Minh họa quá trình cũ → mới:** cùng góc máy, cùng đường chân trời, cùng
  phong cách cho cả hai cảnh, để mắt so sánh được. Cảnh "mới" lớn hơn theo
  cảm giác là đủ; **không** vẽ theo tỷ lệ công suất chính xác rồi để người
  đọc tin đó là tỷ lệ thật, và cũng không vẽ ngược chiều (cảnh mới nhỏ hơn
  khi công suất tăng). Số chính xác nằm ở chữ do code vẽ ngay dưới hai cảnh.

### Chú thích đánh số gắn vị trí

- Chấm tròn đánh số đặt **trên ảnh, tại hạng mục**, do code vẽ. Dải chú
  thích ngay dưới ảnh lặp lại số kèm tên hạng mục và một cụm vai trò ngắn
  ("2 — Nhà máy chính, khâu chế biến"). Chỉ có dải chú thích mà không có chấm
  trên ảnh thì người đọc phải tự đoán hạng mục nào là số mấy; chỉ có chấm mà
  không có dải thì tên hạng mục phải chen vào ảnh.
- Chấm dùng màu ngữ nghĩa của hạng mục: màu doanh nghiệp cho tài sản đang
  chạy, màu nhấn/dự phóng cho hạng mục đang xây hoặc chưa vận hành. Số trong
  chấm sáng trên nền đủ đậm (sàn 36 px, chấm 64–76 px trên canvas 3840), đọc
  được ở 1280; chấm màu nhấn sáng thì số charcoal hoặc dùng bản đậm của màu đó.
- Tối đa khoảng sáu hạng mục được đánh số. Nhiều hơn thì gộp hạng mục phụ vào
  thẻ chữ bên cạnh ("phần còn lại của cụm") thay vì rải mười chấm lên ảnh.
- Đường dẫn (leader line) chỉ khi chấm buộc phải nằm lệch khỏi hạng mục vì
  ảnh quá dày. Ưu tiên dời chấm vào khoảng trống kề hạng mục trước.

### Giới hạn bắt buộc của ảnh tạo

Ảnh tạo bằng AI trong họ trang này là **minh họa nguyên lý**. Nó không phải
mặt bằng đo đạc, không phải ảnh chụp tiến độ, không phải bằng chứng tài sản
tồn tại hay đã hoàn thành tới mức nào. Ba hệ quả thực hành:

1. Dòng nguồn cuối trang nói rõ, một câu: "Sơ đồ là minh họa nguyên lý bằng
   AI; vị trí và tỷ lệ hạng mục không phải vị trí thực tế." Dòng phụ dưới tiêu
   đề cũng nên nhắc ngắn khi ảnh chiếm phần lớn trang ("sơ đồ nguyên lý,
   không phải mặt bằng đo đạc"), vì nhiều người đọc không xuống tới chân trang.
2. Không suy ra số từ ảnh: khoảng cách, diện tích, số dây chuyền, tỷ lệ hoàn
   thành. Mọi số trên trang truy về tài liệu, và ảnh chỉ minh họa quan hệ mà
   tài liệu đã xác nhận (các hạng mục cùng một khu, cạnh hạ tầng nào, cái nào
   đang xây).
3. AI không vẽ chữ, số, logo hay biển tên. Prompt luôn có "no text, no
   numbers, no logos"; toàn bộ nhãn, chấm đánh số, mũi tên và KPI do code vẽ.
   Ảnh trả về có chữ giả trên thân nhà hay thùng hàng thì tạo lại hoặc cắt bỏ
   vùng đó, không để nguyên vì "nhỏ không ai thấy".

Ảnh thật thắng ảnh tạo mỗi khi có: flycam cơ sở thật, ảnh sản phẩm thật, ảnh
công trường thật. Khi dùng ảnh thật, chú thích đánh số vẫn áp dụng y hệt, và
dòng nguồn đổi thành nguồn ảnh kèm ngày chụp nếu biết.

---

## Lớp 2 — Chuỗi đọc: text quy trình đọc

Đây là lớp dễ bị bỏ nhất và cũng là lớp biến một hình mô tả thành một lập
luận. Dạng chuẩn: một hàng 3–5 bước đánh số, mũi tên mảnh giữa các bước, mỗi
bước một tiêu đề ngắn và một tới hai dòng cơ chế. Câu hỏi của chuỗi viết ngay
trên nó bằng chữ nhỏ đậm ("Vì sao đặt cạnh nhau lại có giá trị", "Tiền đi qua
đâu trước khi thành lợi nhuận", "Điều gì phải đúng theo thứ tự").

### Quy tắc

- **Số bước:** bốn là điểm ngọt. Ba khi cơ chế thật sự có ba khâu; năm là trần,
  và năm bước thì mỗi bước chỉ còn một dòng cơ chế. Sáu bước trở lên nghĩa là
  chuỗi đang cố làm việc của một trang quy trình riêng.
- **Mỗi bước một cơ chế, viết bằng động từ.** Tiêu đề tối đa khoảng sáu từ
  ("Nguyên liệu vào bằng đường thủy", "Chế biến tại chỗ", "Hạ nguồn trong hệ
  thống"). Dòng cơ chế một tới hai dòng, khoảng 15–28 từ, nói *vì sao* khâu
  này rẻ hơn, nhanh hơn hay chắc hơn — kèm một con số khi có số thật ("khoảng
  X% đầu vào của mảng hạ nguồn do chính doanh nghiệp cung cấp"). Bước không có
  số vẫn phải có cơ chế cụ thể; "tối ưu hóa vận hành" không phải cơ chế.
- **Thứ tự là thứ tự thật:** dòng chảy vật chất, dòng tiền, hoặc thứ tự điều
  kiện phải đúng. Đảo hai bước mà chuỗi vẫn đọc được thì nó chưa phải chuỗi,
  nó là danh sách — viết lại cho tới khi thứ tự có nghĩa.
- **Bước cuối thường là mặt trái.** Đây là đặc điểm nhận diện của mẫu: ba bước
  đầu xây lợi thế, bước cuối đổi nền sang bản nhạt của màu rủi ro và nói cái
  giá của chính lợi thế đó ("Nhưng rủi ro cũng tập trung: một cụm, một hạ
  tầng điện nước — sự cố tại đây chạm toàn bộ doanh nghiệp cùng lúc"). Mặt
  trái phải sinh ra từ cùng cơ chế vừa khen, không phải một rủi ro chung chung
  dán vào cuối. Chỉ bỏ bước mặt trái khi trang rủi ro ngay sau đó gánh hẳn
  việc này, và khi đó bước cuối là điều kiện kiểm chứng.
- **Mũi tên dẫn mắt, không trang trí.** Mũi tên mảnh, một màu, nằm giữa các
  hộp ở cùng một cao độ. Hộp bước dùng nền nhạt của màu ngữ nghĩa, không viền
  đậm, không badge ngoài chấm số.
- Chuỗi không lặp chú thích của ảnh. Ảnh nói cái gì nằm đâu; chuỗi nói vì sao
  cách nằm đó đáng tiền.

### Khi nào dùng chuỗi đọc

Dùng khi trang có một cơ chế theo thứ tự mà hình chính không tự nói được:
tích hợp dọc, lợi thế vị trí, mô hình thu phí, vòng đời dự án, đường đi của
vốn lưu động. Không dùng khi nội dung là so sánh ngang (dùng thanh xếp hạng),
khi biểu đồ cầu nối đã là chuỗi rồi (waterfall tự nó có thứ tự), hoặc khi bạn
phải bịa bước thứ tư cho đủ hàng.

---

## Lớp 3 — Dải "đọc thế nào / ý nghĩa"

Dải cuối trang, thường là khối đậm màu doanh nghiệp hoặc khối nhạt có đường
kẻ trên, chứa **hai tới ba ý nhân quả**. Nhãn dải nói đúng việc của nó: "Đọc
cụm này thế nào", "Đọc bốn ô này cùng nhau", "Ý nghĩa", "Điều này chạm mô hình
ở đâu". Không dùng "Insight", "Key Takeaway" hay "Kết luận" chung chung.

### Cấu trúc mỗi ý

Một tiêu đề kết luận ngắn, rồi một tới hai dòng giải thích. Tiêu đề tốt gần
như luôn chứa một sự dè dặt — "nhưng", "không phải", "chỉ khi", "vẫn là" — vì
ý nghĩa thật của một lợi thế nằm ở giới hạn của nó:

- "Tích hợp dọc là thật, nhưng mỏng" — rồi giải thích bằng hai tỷ lệ có mẫu số
  khác nhau, và kết luận doanh nghiệp thực chất vẫn là người bán ra thị trường.
- "Hạ tầng cạnh bên là lợi thế chi phí, không phải rào cản" — nó bảo vệ biên,
  nó không tạo cầu, và đối thủ lớn cũng có nó.
- "Biến số quyết định vẫn là tốc độ lấp đầy" — khoảng cách giữa hiệu quả dự
  án và chi phí vốn chỉ khép lại khi sản lượng, giá bán và chênh lệch đầu vào
  cùng thuận.

### Quy tắc

- **Mỗi ý chạm một dòng tài chính gọi tên được:** doanh thu, biên, dòng tiền,
  vốn lưu động, đòn bẩy, hoặc rủi ro cụ thể trong mô hình. Ý không chạm dòng
  nào là ý trang trí.
- **Ít nhất một ý là mặt trái hoặc giới hạn** của điều trang vừa khen, trừ khi
  bước cuối của chuỗi đọc đã gánh hẳn mặt trái và dải chuyển sang hệ quả cho
  dự phóng. Trang mà cả chuỗi lẫn dải đều chỉ khen là trang quảng cáo.
- **Cấm dải sáo rỗng lặp biểu đồ.** "Doanh nghiệp có vị thế tốt và triển vọng
  tích cực" không qua được bài kiểm tra nào. Thử bằng câu hỏi: người đọc kỹ có
  thể không đồng ý với ý này không? Không ai không đồng ý được thì nó không
  chứa thông tin.
- Hai ý thì mỗi ý được dài hơn; ba ý là chuẩn cho trang hình lớn; bốn ý gần
  như luôn nghĩa là hai ý trong đó nên gộp. Một ý duy nhất hợp khi trang đã
  dày (cơ cấu kèm luồng) — khi đó nó là một câu hai vế: lợi ích, gạch ngang,
  cái giá phải gánh.
- Dải đậm cuối trang vẫn chịu luật mật độ của skill: khối kết luận đậm tối đa
  khoảng một phần ba số trang của deck. Trang họ này xứng đáng có dải; trang
  phân tích thường thì cân nhắc bản nhạt hoặc bỏ dải và để hàm ý nằm trong
  chữ đầu trang.

---

## Năm mẫu

Tỷ lệ dưới đây tính trên lưới 12 cột và chiều cao vùng nội dung. Chúng là điểm
khởi đầu có lý do, không phải khuôn: dữ liệu thật của trang vẫn quyết định.

### Mẫu 1 — Cụm tài sản isometric + định lượng bên

**Hợp loại:** C (tổng quan), G (mô hình kinh doanh), J (dự án), đôi khi I khi
vị trí là luận điểm ngành.

**Cấu trúc vùng:**

| Vùng | Đất |
|---|---|
| Tiêu đề kết luận + dòng phụ (kèm "sơ đồ nguyên lý, không phải mặt bằng đo đạc") | 12 cột, ~12% chiều cao |
| Isometric cụm tài sản + dải chú thích đánh số ngay dưới ảnh | 8 cột trái, ~48% |
| Cột định lượng: thanh công suất/quy mô từng hạng mục + thẻ "phần còn lại" | 4 cột phải, cùng chiều cao với ảnh |
| Chuỗi đọc 4 bước, bước cuối là mặt trái | 12 cột, ~16% |
| Dải "đọc cụm này thế nào", 3 ý | 12 cột, ~16% |
| Dòng nguồn + tuyên bố minh họa AI | Chân trang |

Điểm làm mẫu này chạy được là **cột định lượng đứng cạnh ảnh, không nằm trong
ảnh**. Ảnh cho quan hệ không gian; thanh ngang cho quy mô thật theo tỷ lệ, với
hạng mục đang chạy tô đặc màu doanh nghiệp và hạng mục tương lai gạch chéo màu
dự phóng, mỗi thanh một dòng vai trò ("trụ cột lợi nhuận hiện tại", "lớn hơn
hai cơ sở cũ cộng lại"). Người đọc không bao giờ phải đoán quy mô từ hình vẽ.
Hạng mục không cùng đơn vị (công suất sản phẩm hạ nguồn, đơn vị cảng) không
ép vào cùng thang thanh; chúng xuống thẻ chữ "phần còn lại của cụm" với đơn
vị riêng và tỷ lệ sở hữu nếu liên quan.

**Không dùng khi:** tài sản rải nhiều địa điểm xa nhau (khi đó bản đồ là hình
đúng, isometric một cụm sẽ nói dối về địa lý); chỉ có một cơ sở duy nhất
không có quan hệ nào để cho thấy; không xác nhận được quan hệ vị trí từ tài
liệu. Ngân hàng và chứng khoán xem mục chuyển ngành ở cuối.

**Lỗi thường gặp:** chấm đánh số chỉ có trong dải chú thích chứ không trên
ảnh; thanh công suất trộn đơn vị; dự án tương lai tô đặc như đã chạy; chuỗi
bốn bước toàn khen; ảnh đẹp tới mức cột định lượng bị bóp còn 2 cột và chữ
phải thu nhỏ.

### Mẫu 2 — Cơ cấu sở hữu kèm luồng vận hành, hai tầng

**Hợp loại:** E là chính, gánh thêm G khi luồng nội bộ là lý do cơ cấu tồn
tại. Đây là trang dày nhất trong họ này và nó chỉ hợp khi cả hai câu hỏi —
"ai sở hữu ai" và "hàng/tiền chạy ra sao" — cùng phục vụ một luận điểm.

**Cấu trúc vùng:**

| Vùng | Đất |
|---|---|
| Tiêu đề + chú giải loại mũi tên (sở hữu / luồng nội bộ / bán ra ngoài) | 12 cột, ~10% |
| Tầng trên — org chart: hộp "vì sao quan trọng?" một bên, công ty mẹ giữa, liên kết bên kia; đơn vị con hàng dưới, mỗi nút có ảnh cơ sở, vai trò, 2–3 số neo | 12 cột, ~38% |
| Tầng dưới — luồng: dải chevron Đầu vào → Sản xuất → Hai kênh đầu ra → Hợp nhất; ảnh vật thể thật từng nút, kênh rẽ nhánh có tỷ trọng | 12 cột, ~38% |
| Dải "ý nghĩa" một câu hai vế | 12 cột, ~8% |

Ba chi tiết giữ trang này không loạn:

1. **Tỷ lệ sở hữu nằm trên đường nối**, trong chấm hoặc nhãn đậm tại điểm rẽ,
   và liên kết phân biệt với công ty con bằng nét đứt cộng vị trí lệch trục —
   không chỉ bằng màu. Hộp "vì sao quan trọng?" ở tầng trên nói ngay hàm ý sở
   hữu ("không có cổ đông thiểu số ở hai mắt xích lõi, nên lợi nhuận sau
   nghĩa vụ nợ thuộc về cổ đông công ty mẹ") thay vì để người đọc tự suy.
2. **Hai loại mũi tên không bao giờ giống nhau.** Đường sở hữu mảnh, gấp khúc,
   không đầu mũi tên lớn; mũi tên luồng đậm, có màu riêng cho nội bộ và cho
   bán ra ngoài, và chú giải nằm ngay dưới tiêu đề. Đây là chỗ trang hai tầng
   hay tự mâu thuẫn nhất.
3. **Hộp hợp nhất và lưu ý mẫu số là phần tài chính của tầng dưới.** Khối đậm
   cuối luồng giải thích doanh thu nội bộ bị loại trừ khi hợp nhất nên không
   cộng trùng, kèm một dòng gỡ cái bẫy mẫu số của ngành (tỷ lệ chuyển nội bộ
   tính trên sản lượng khác tỷ lệ tự cung tính trên nhu cầu của mảng hạ
   nguồn). Thiếu hộp này, tầng dưới chỉ là sơ đồ quy trình đẹp.

Số neo trong nút org chart giữ ở hai tới ba, viết bằng typography đậm hoặc
chip rất hạn chế; nút nào cũng bốn chip thì trang thành bảng giá. Tỷ trọng
trên kênh đầu ra ghi rõ mẫu số ngay tại chỗ ("~X% sản lượng", "100% nội địa").

**Không dùng khi:** cơ cấu chỉ có công ty mẹ và một đơn vị con không hoạt
động; luồng nội bộ không đáng kể hoặc không có số; org chart tự nó đã cần cả
trang vì nhiều tầng. Khi đó tách E và G thành hai trang, mỗi trang giữ chuỗi
đọc hoặc dải ý nghĩa của riêng nó.

**Lỗi thường gặp:** ảnh cơ sở cho đơn vị không có cơ sở; % sở hữu giấu trong
hộp; hai kênh đầu ra không ghi mẫu số; dải ý nghĩa lặp lại hộp "vì sao quan
trọng?" thay vì nói cái giá (gánh toàn bộ vốn vay và rủi ro hấp thụ công suất).

### Mẫu 3 — SWOT 2×2 quanh chủ thể trung tâm

**Hợp loại:** loại phụ SWOT, phục vụ I (vị thế) và mở đường cho M (rủi ro).

**Cấu trúc vùng:** bốn ô chia đều 6+6 cột, hai hàng, chiếm ~68% chiều cao;
isometric hoặc ảnh chủ thể đặt chồng tại giao điểm bốn ô, rộng khoảng 3 cột,
kèm một nhãn neo duy nhất dưới ảnh (biến số trung tâm của luận điểm, ví dụ
"công suất hiện tại → công suất sau mở rộng"). Dải "đọc bốn ô này cùng nhau"
3 ý chiếm ~16% cuối trang. Dòng phụ dưới tiêu đề nêu phạm vi và kỷ luật của
trang: SWOT tại thời điểm nào, "mỗi luận điểm gắn với một tác động kinh tế,
không chấm điểm".

- **Mỗi ô đúng ba luận điểm**, mỗi luận điểm là tiêu đề đậm một dòng cộng một
  tới hai dòng cơ chế có số thật khi có. Luận điểm không gắn được với tác động
  kinh tế nào ("đội ngũ giàu kinh nghiệm" đứng một mình) thì hoặc viết lại
  thành cơ chế ("hai cơ sở cũ chạy trên công suất thiết kế nhiều năm, nên đội
  vận hành và bảo trì không phải xây từ đầu") hoặc cắt.
- **Ảnh chất liệu nhỏ ở góc mỗi ô**, cùng kích thước, cùng vị trí tương đối,
  để bốn ô phân biệt được bằng chất liệu chứ không chỉ bằng màu nền. Màu nền
  ô là bản nhạt của vai trò ngữ nghĩa: doanh nghiệp cho điểm mạnh, rủi ro cho
  điểm yếu, và hai ô ngoài (cơ hội, thách thức) nhạt hơn hai ô trong.
- **Ảnh trung tâm phải là chủ thể của luận điểm**, không phải logo phóng to.
  Nó thường là chính cụm tài sản hoặc dự án mà bốn ô đang tranh luận về; nhãn
  neo dưới nó là con số mà cả bốn ô cùng chạm vào. Ảnh trung tâm che chữ thì
  thu ảnh, không thu chữ.
- **Dải cuối đọc tương tác giữa các ô, không tóm tắt từng ô.** Dạng chuẩn ba
  ý: điểm mạnh rút ngắn được rủi ro nào; nhưng quy mô của thách thức lớn hơn
  lợi thế cũ ở đâu; biến số quyết định cuối cùng là gì và nó khép lại khi nào.
  Đây là phần phân biệt SWOT phân tích với SWOT trang trí.

**Không dùng khi:** không đủ dữ liệu thật cho cả bốn ô. Thiếu bằng chứng cho
một ô thì **không bịa luận điểm cho đủ 2×2** — chuyển sang trang vị thế bằng
biểu đồ, hoặc trang "lợi thế và giới hạn của nó" hai cột với những gì đã kiểm
chứng được. Cũng không dùng khi SWOT là xương sống luận điểm và mỗi góc xứng
đáng một trang chứng minh riêng (xem SWOT mở rộng trong `loai-slide-A-M.md`);
mẫu này là trang tổng, và nó có thể đứng đầu cụm đó.

**Lỗi thường gặp:** chấm điểm hay trọng số bịa cho từng ô; cơ hội viết thành
kế hoạch đã công bố; thách thức chung chung không số; ảnh trung tâm là ảnh bìa
dùng lại nguyên trạng không mang thông tin mới; dải cuối lặp lại bốn ô.

### Mẫu 4 — Tóm tắt luận điểm dạng quá trình

**Hợp loại:** B (tóm tắt quyết định) khi luận điểm xoay quanh một quá trình
vật chất — mở rộng công suất, xây dự án, chuyển đổi mô hình. Cũng hợp trang mở
đầu cụm J.

**Cấu trúc vùng:**

| Vùng | Đất |
|---|---|
| Tiêu đề kết luận + hai dòng bối cảnh (điều gì đổi, quan điểm phản ánh chênh lệch nào) | 12 cột, ~18% |
| Cột quá trình: 3 hàng, mỗi hàng một nhãn luận điểm + minh họa + số neo | 6–7 cột trái, ~72% |
| Cột số: bảng dự phóng rút gọn trên, kết quả các phương pháp định giá dưới, một dòng lưu ý phạm vi | 5–6 cột phải |

Ba hàng của cột trái **là một chuỗi nhân quả dọc**, nối bằng dấu chuyển nhỏ
giữa các hàng, và thứ tự của chúng là thứ tự của luận điểm: điều gì thay đổi
về vật chất (cũ → mới, số công suất trước/sau ngay dưới hai cảnh) → cái giá
tài chính của thay đổi đó (công trường đang xây, tổng vốn đầu tư) → câu hỏi
hiệu quả còn mở (hiệu quả dự án đặt cạnh chi phí vốn, hai số cùng một cụm để
khoảng cách giữa chúng là thông điệp). Người đọc lướt cột trái trong mười giây
đã có câu chuyện; cột phải cho số để kiểm chứng câu chuyện đó.

- Minh họa mỗi hàng đúng trạng thái thật: dự án đang xây có cần cẩu và kết
  cấu dở dang. Hàng hiệu quả dùng hình định lượng nhỏ do code vẽ, không dùng
  ảnh AI vẽ biểu đồ.
- Cột phải giữ kỷ luật tóm tắt: bảng dự phóng chỉ vài dòng và vài năm quyết
  định, kết quả định giá trình bày theo từng phương pháp, và **một dòng lưu ý
  phạm vi bắt buộc** khi các số đó chưa phải giá mục tiêu chính thức. Dòng lưu
  ý này là một phần của mẫu, không phải chữ nhỏ tùy chọn.
- Quan điểm đầu tư vẫn phải đọc được ngay ở đầu trang theo chuẩn loại B; mẫu
  quá trình không được đẩy quan điểm xuống chân trang.

**Không dùng khi:** luận điểm không có quá trình vật chất nào (định giá lại
thuần túy, câu chuyện cổ tức, ngân hàng) — ép ba hàng ảnh vào đó sẽ sinh ảnh
trang trí. Khi đó giữ cấu trúc ba hàng nhân quả nhưng thay minh họa bằng số
neo lớn và hình định lượng nhỏ, hoặc quay về loại B chuẩn.

**Lỗi thường gặp:** ba hàng là ba chủ đề rời thay vì một chuỗi; cảnh "mới" vẽ
như đã vận hành; bảng dự phóng phình thành bảng tài chính đầy đủ; thiếu dòng
lưu ý phạm vi định giá; KPI mỗi hàng một kiểu trình bày.

### Mẫu 5 — Mục lục ba cột cho báo cáo dài

**Hợp loại:** loại phụ mục lục, khi báo cáo dài khoảng 35 trang trở lên hoặc
có nhiều mục con tới mức một cột dọc phải thu nhỏ chữ. Báo cáo ngắn vẫn dùng
mục lục một cột trang trọng trong `loai-slide-A-M.md`; đây là biến thể theo độ
dài, không thay thế nó.

**Cấu trúc vùng:** ba cột mỗi cột 4 cột lưới, chương chảy theo cột từ trái
sang phải, không cắt một chương qua hai cột nếu tránh được. Mỗi chương: số La
Mã và tên chương đậm màu doanh nghiệp, dưới là mục con đánh số, chấm dẫn mảnh
tới số trang căn phải màu nhấn. Đầu trang một dòng định danh tài liệu (tên
doanh nghiệp, mã, loại báo cáo). Cuối trang một dải đậm duy nhất chứa **lộ
trình lập luận của báo cáo trong một câu** ("Báo cáo đi từ thị trường và chi
phí, qua dự án mở rộng, đến dự phóng và định giá") kèm tổng số trang và ngày.

Dải lộ trình đó là lớp 3 của hợp đồng áp vào mục lục: nó nói các chương nối
nhau thành lập luận nào, thứ mà danh sách chương tự nó không nói. Ngoài dải
này, mục lục không có ảnh, không icon, không thẻ — mật độ chữ cao nhưng phân
cấp thuần typography. Số trang dựng từ tiêu đề và thứ tự thật sau khi deck đã
chốt, khớp số in thật; hàng không số chương (liên hệ, điều khoản) không đeo
dấu gạch ngang giả làm số.

**Lỗi thường gặp:** cột lệch nhau quá nhiều vì chia chương máy móc; chấm dẫn
đậm hơn chữ; số trang của bản nháp còn sót sau khi thêm slide; dải cuối viết
câu khẩu hiệu thay vì lộ trình thật của báo cáo này.

---

## Chuyển ngành: khi không có nhà máy để vẽ

Hợp đồng ba lớp giữ nguyên; asset của lớp 1 đổi theo Sector Profile. Vẽ
isometric nhà máy cho ngân hàng hay công ty chứng khoán là sai ngành dù ảnh
đẹp, và ảnh tòa nhà văn phòng chung chung cũng không mang thông tin nào.

| Mẫu gốc | Ngân hàng | Chứng khoán / dịch vụ |
|---|---|---|
| Cụm tài sản chú thích đánh số | Sơ đồ dòng vốn chú thích đánh số: nguồn huy động → kho vốn → phân bổ tín dụng và dịch vụ → thu nhập; hoặc bản đồ mạng lưới thật khi địa lý là luận điểm | Sơ đồ cấu trúc khách hàng và sản phẩm: nhóm khách hàng → kênh → sản phẩm → doanh thu phí |
| Cột định lượng bên | Thanh quy mô nguồn vốn, dư nợ theo phân khúc, chi phí vốn từng nguồn | Thị phần, dư nợ cho vay ký quỹ, doanh thu từng mảng |
| Org chart + luồng | Sở hữu ở trên; luồng vốn và hai van rò rỉ (chi phí vốn, dự phòng) ở dưới | Sở hữu ở trên; luồng khách hàng và dòng phí ở dưới |
| Vật thể từng nút | Không có vật thể — nút là khối typography có số neo và một hình định lượng nhỏ | Như ngân hàng; ảnh không gian giao dịch thật chỉ khi nó là bằng chứng mạng lưới |
| SWOT quanh chủ thể | Chủ thể trung tâm là sơ đồ cấu trúc bảng cân đối rút gọn hoặc biến số trung tâm (chi phí vốn, chất lượng tài sản) | Biến số trung tâm của luận điểm, ví dụ thị phần và đòn bẩy |
| Tóm tắt quá trình | Ba hàng nhân quả bằng số neo: tăng trưởng tín dụng → áp lực vốn → hiệu quả trên vốn | Ba hàng: thanh khoản thị trường → dư nợ và thị phần → hiệu quả trên vốn |

Bất động sản và điện nằm giữa: chúng có tài sản thật nên isometric và flycam
dùng được, nhưng chú thích đánh số bám vào phân khu dự án hay tổ máy, và cột
định lượng là quỹ đất/pháp lý/tiến độ hoặc công suất/sản lượng theo Sector
Profile. Phối cảnh dự án ghi rõ là phối cảnh.

## Khi nào không dùng họ trang này

- **Biểu đồ vẫn thắng khi nó là bằng chứng đúng nhất.** Xu hướng mười năm, cầu
  nối lợi nhuận, ma trận độ nhạy, football field — những trang đó không cần
  ảnh, và thêm ảnh vào sẽ lấy đất của bằng chứng. Chuỗi đọc và dải ý nghĩa
  cũng chỉ thêm khi chúng mang thông tin thật: một trang H mà chữ đầu trang đã
  nói cơ chế và hàm ý đầy đủ thì dải cuối sẽ lặp lại chính nó.
- Không có quan hệ không gian, quy trình hay cấu trúc nào để cho thấy.
- Dữ liệu chưa kiểm chứng đủ để đánh số hạng mục hay ghi tỷ trọng lên luồng.
  Hình càng cụ thể, số bịa càng trông đáng tin — đó là lý do kỷ luật số liệu
  siết chặt hơn ở họ trang này, không lỏng hơn.
- Deck đã có nhiều trang hình lớn liên tiếp. Nhịp deck vẫn cần trang phân
  tích và trang nghỉ; năm trang isometric liền nhau làm mất giá trị của cả năm.

## Giới hạn trình bày chung

- Hạn chế badge, chip và pill: chấm đánh số, nhãn sở hữu trên đường nối và
  nhãn neo dưới ảnh trung tâm là những viên duy nhất được phép theo mặc định.
  Số neo trong nút ưu tiên typography đậm.
- Chữ nhỏ không phải cách nhồi thêm lớp. Sàn format chung vẫn giữ ở họ trang
  này — thân 38, chú thích hạng mục 33 trên canvas 3840, dải ý nghĩa tối đa
  khoảng 90 từ (`format-chung-linh-hoat.md`); chật thì thu hồi đất chết, cắt
  bước, cắt ý, hoặc tách trang.
- Một dòng nhãn minh họa mỗi trang, cộng câu tuyên bố trong dòng nguồn khi ảnh
  là sơ đồ nguyên lý. Không rải nhãn "hình minh họa" lên từng ảnh nhỏ.
- Màu vẫn theo vai trò ngữ nghĩa của báo cáo. Mẫu không mang theo palette của
  báo cáo nào; nền hộp bước, nền ô SWOT và dải cuối đều suy từ palette đã chốt
  trong Sector Profile.
- Họ trang này là nơi hệ bề mặt (SKILL.md mục 5) hiện rõ nhất, và nó cũng là
  bằng chứng cho hệ đó: những trang được duyệt làm chuẩn đều có ô màu ngành
  nhạt, dải đậm cuối trang, ảnh chiếm đất thật và một màu nhấn duy nhất cho
  số quyết định, trong khi trang chart trắng phẳng của cùng một hệ thống bị
  chê nhạt. Đừng để trang hình dẫn gánh hết màu của deck rồi bỏ phần tài
  chính trắng; panel, dải và vật thể neo phải đi tiếp vào các trang sau.

## Pseudo-spec helper cho `templates/report_common.py`

Ba helper dưới đây chưa được thêm vào template trong đợt này, vì code chưa
chạy kiểm chứng được thì không nên nằm trong skill công khai. Spec đủ chặt để
người viết code lần sau cài đặt thẳng, và nó bám quy ước sẵn có của `Page`
(`card`, `arrow`, `para`, màu theo vai trò, canvas 3840).

```text
numbered_callouts(page, img_box, items, legend_y, ...)
  items: [(x_frac, y_frac, tên, vai_trò, trạng_thái)]  # tọa độ tương đối trong ảnh
  - vẽ chấm tròn tại (x_frac, y_frac) của img_box, số trắng ở giữa;
    trạng_thái "đang chạy" dùng PRIMARY, "tương lai" dùng FORECAST
  - vẽ dải chú thích dưới ảnh: chấm nhỏ cùng màu + "tên — vai trò",
    chia đều theo chiều rộng img_box, chữ >=27px
  - cảnh báo (in ra, không im lặng) khi hai chấm gần nhau hơn 90px
    hoặc chú thích tràn phần đất của nó

reading_chain(page, x, y, total_w, question, steps, ...)
  steps: [(tiêu_đề, cơ_chế, loại)]  # loại: "cơ chế" | "mặt trái" | "kiểm chứng"
  - question là dòng chữ nhỏ đậm trên chuỗi
  - 3-5 hộp nền nhạt, mũi tên mảnh giữa các hộp ở cùng cao độ;
    hộp "mặt trái" dùng RISK_L, còn lại dùng LIGHT
  - chấm số ở góc trên trái mỗi hộp; tiêu đề <=2 dòng, cơ chế <=3 dòng
  - lỗi cứng khi steps ngoài khoảng 3-5 hoặc cơ chế tràn hộp:
    người gọi phải cắt chữ, helper không tự thu nhỏ font

meaning_band(page, box, label, ideas, dark=True, ...)
  ideas: [(tiêu_đề_kết_luận, giải_thích)]  # 1-3 ý
  - dải đậm PRIMARY (dark=True) hoặc nhạt có đường kẻ trên;
    label nhỏ đậm ở trên trái, các ý chia cột đều, đường kẻ dọc mảnh giữa ý
  - một ý duy nhất thì trải ngang, chữ lớn hơn một nấc
  - cảnh báo khi ý nào quá 3 dòng giải thích hoặc label thuộc danh sách
    sáo rỗng ("Insight", "Key Takeaway", "Kết luận")
```

Cả ba helper đều phải từ chối tràn chữ thay vì thu nhỏ font, vì thu nhỏ lặng
lẽ là cách các trang dày nhất của họ này hỏng.

## QA riêng cho họ trang này

Ngoài checklist chung trong `qa-checklist.md`:

- [ ] Che ảnh đi thì mất thông tin thật; đọc riêng chuỗi thì thành lập luận;
      dải cuối nói điều hình chưa nói.
- [ ] Chấm đánh số nằm trên ảnh tại đúng hạng mục, khớp dải chú thích, đọc
      được ở 1920, 1280 và thumbnail.
- [ ] Ảnh tạo có tuyên bố minh họa nguyên lý; không số nào suy ra từ ảnh;
      không chữ giả còn sót trong ảnh.
- [ ] Trạng thái trong ảnh khớp trạng thái thật: đang xây thì đang xây, tương
      lai thì gạch chéo ở phần định lượng.
- [ ] Chuỗi 3–5 bước, thứ tự có nghĩa, bước cuối là mặt trái sinh ra từ cùng
      cơ chế (hoặc điều kiện kiểm chứng có lý do).
- [ ] Dải ý nghĩa 2–3 ý, mỗi ý chạm một dòng tài chính gọi tên được, ít nhất
      một ý là giới hạn; không ý nào lặp biểu đồ.
- [ ] Tỷ trọng trên luồng và kênh ghi rõ mẫu số; hộp hợp nhất/mẫu số có mặt
      khi luồng nội bộ đáng kể.
- [ ] SWOT đủ bằng chứng cho cả bốn ô, hoặc đã chuyển sang dạng khác thay vì
      bịa cho đủ 2×2.
- [ ] Ngành không có nhà máy thì asset là dòng vốn/khách hàng/cấu trúc sản
      phẩm, không phải isometric công nghiệp.
- [ ] Badge chỉ còn chấm số, nhãn sở hữu và nhãn neo; chữ không dưới chuẩn.

## Hạng mục phải có thật, và hình không chỉ ở phần đầu

Mỗi hạng mục trong ảnh cụm tài sản cần nguồn xác nhận tồn tại, cơ chế và trạng thái tại ngày báo cáo. Hạng mục chưa kiểm chứng thì bỏ, không vẽ rồi chú thích dè dặt. Ví dụ trong file này nên đọc như câu hỏi (nguyên liệu vào bằng gì, sản phẩm ra bằng gì, ai sở hữu hạ tầng đó, dự án đang ở trạng thái nào) chứ không chép nguyên bộ hạng mục.

Biểu đồ và hình không loại trừ nhau. Biểu đồ giữ vai trò bằng chứng chính; vật thể neo đứng cạnh nó để nói con số đó là thứ gì ngoài đời. Chỉ bỏ hình khi nó trượt bài kiểm tra che ảnh hoặc lấy đất của bảng cần toàn trang. Các mẫu nhỏ cho trang sau gồm vật thể neo cạnh biểu đồ, dải vật thể ba bước cho vốn lưu động, thẻ sự kiện có ảnh cho rủi ro, thanh sản phẩm có vật thể ở đầu thanh, ảnh thời kỳ gắn mốc timeline, và sơ đồ cơ chế đầu vào ra sản phẩm có số trên mũi tên.
