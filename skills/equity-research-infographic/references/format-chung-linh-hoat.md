# Format chung linh hoạt — typography, không gian và QA độ phân giải

File này là **chuẩn đọc và chuẩn chất lượng dùng chung cho mọi báo cáo sau**.
Nó cố định những thứ người đọc có quyền kỳ vọng ở mọi trang: chữ đủ lớn,
tương phản đủ mạnh, không khoảng trống chết, đọc được toàn trang trên laptop
Full HD mà không zoom liên tục. Nó **không** cố định bố cục. Ngành, mô hình
kinh doanh và loại slide vẫn quyết định hình, màu, ảnh và cách chia đất, theo
Sector Profile, mười ba loại slide A–M và hệ bề mặt trong SKILL.md mục 5.

Cách phân biệt đơn giản: format chung trả lời "trang này có đọc được không",
thiết kế thích ứng trả lời "trang này nên trông thế nào". Một trang ngân hàng
và một trang nhà máy dùng cùng thang chữ và cùng ngưỡng QA, nhưng không dùng
chung bố cục, palette hay hệ hình. Ai biến file này thành template — mọi trang
cùng vị trí tiêu đề, cùng hai panel, cùng dải cuối — đã dùng sai nó.

## 1. Khổ chuẩn và phép quy đổi

Skill vẽ trên canvas rộng **3840 px**: trang độc lập 16:9 là 3840×2160, vùng
nội dung dưới slide master khoảng 3840×1976. Hai khổ dùng chung thang chữ vì
chiều rộng bằng nhau; trang dưới master chỉ ít đất dọc hơn, nên ngân sách diện
tích tính theo chiều cao thật của vùng nội dung chứ không nới chữ cho vừa.

Người đọc gần như không bao giờ xem ở 3840. Họ xem toàn trang trên laptop
1920×1080, và không ít người xem ở 1280×720 (màn phụ, cửa sổ chia đôi, máy
chiếu). Vì vậy mọi cỡ chữ trong skill phải được phán xét bằng **px hiệu dụng
sau khi thu nhỏ**, không phải px trên canvas:

| Khổ xem | Hệ số so với canvas 3840 | Thân chữ 38 px thành | Chú thích 33 px thành |
|---|---|---|---|
| 3840 (canvas) | 1,00 | 38 | 33 |
| 1920×1080 (Full HD) | 0,50 | 19,0 | 16,5 |
| 1280×720 | 0,333 | 12,7 | 11,0 |

Chuẩn cũ (thân 29, chú thích 25) cho ra 9,7 px và 8,3 px ở 1280 — nhỏ hơn chữ
chân trang của một trang web, và đó chính là lý do người đọc phải zoom. Thang
dưới đây tăng vùng khó đọc lên khoảng 25–35%, nhưng phần trăm chỉ là hệ quả;
tiêu chí thật là sàn px hiệu dụng: **thân chữ không dưới khoảng 12,5 px, nhãn
và chú thích không dưới 11 px, dòng nguồn không dưới 10 px khi xem toàn trang
ở 1280×720.** Dòng nguồn là ngoại lệ duy nhất được nhỏ hơn nhãn, vì nó để tra
cứu chứ không để đọc luồng lập luận — và nó vẫn phải đạt tương phản đầy đủ.

Lưu ý vùng nội dung dưới master: khi trang hoàn chỉnh (kể cả master) được thu
về 1280, vùng nội dung còn nhỏ hơn hệ số 0,333 một chút nếu master chiếm đất
dọc. QA vì vậy chạy trên **trang xuất cuối cùng**, không chạy trên ảnh nội
dung rời.

## 2. Thang typography theo vai trò

"Cỡ mục tiêu" là khoảng làm việc bình thường. "Sàn cứng" là giới hạn dưới mà
không lý do bố cục nào được phá: chạm sàn mà vẫn không vừa thì biên tập lại
hoặc chia trang (mục 5), không thu nhỏ tiếp. Cột px hiệu dụng tính cho sàn.

| Vai trò | Cỡ mục tiêu (3840) | Sàn cứng | Sàn ở 1920 / 1280 | Độ đậm và ghi chú |
|---|---|---|---|---|
| Tiêu đề bìa | 150–220 | 132 | 66 / 44 | Serif đậm; bìa ít chữ, cỡ theo độ dài tên |
| Tiêu đề trang (kết luận) | 88–104 | 80 | 40 / 26,7 | Serif đậm, tối đa 2 dòng; dài hơn thì viết lại kết luận, không co chữ |
| Standfirst / dòng phụ dưới tiêu đề | 40–46 | 38 | 19 / 12,7 | Sans 500; một câu, không lặp tiêu đề |
| Kicker chương | 32–36 | 32 | 16 / 10,7 | Sans 700, viết hoa, giãn chữ nhẹ; một dòng |
| Tiêu đề panel / chart / bảng | 44–52 | 42 | 21 / 14 | Sans 700; là kết luận nhỏ hoặc tên bằng chứng + đơn vị |
| Thân phân tích | 38–42 | 38 | 19 / 12,7 | Sans 400–500, charcoal; xem ngân sách từ ở mục 4 |
| Ý dẫn đậm đầu đoạn/bước | 40–44 | 38 | 19 / 12,7 | Sans 700, màu doanh nghiệp hoặc charcoal |
| KPI chính (số neo trang) | 128–184 | 120 | 60 / 40 | Sans 700; số gánh trang được phép lớn hơn khoảng này |
| KPI phụ | 76–108 | 72 | 36 / 24 | Sans 700 |
| Nhãn KPI + đơn vị đi kèm | 34–38 | 34 | 17 / 11,3 | Sans 500–700; đơn vị không nhỏ hơn nhãn quá 2 px |
| Nhãn giá trị trên chart | 36–42 | 36 | 18 / 12 | Sans 700 cho chuỗi nhấn, 500 cho bối cảnh |
| Nhãn trục, hạng mục, năm | 34–38 | 34 | 17 / 11,3 | Sans 500; năm dự phóng thêm F, không chỉ đổi màu |
| Chú giải, đường tham chiếu, đơn vị chart | 33–36 | 33 | 16,5 / 11 | Sans 500–700; nhãn tham chiếu thường quan trọng nhất hình, đừng cho nó cỡ nhỏ nhất |
| Đầu cột / tiêu đề nhóm bảng | 36–40 | 36 | 18 / 12 | Sans 700 trên dải màu |
| Ô bảng thường | 36–40 | 36 | 18 / 12 | Số căn theo hàng đơn vị |
| Ô bảng số dày / phụ lục | 34–38 | 34 | 17 / 11,3 | Ngoại lệ duy nhất cho bảng tra cứu; vẫn không xuống dưới 34 |
| Chú thích ảnh, dải hạng mục đánh số | 33–36 | 33 | 16,5 / 11 | Sans 400–500 |
| Số trong chấm đánh số | 36–42 | 36 | 18 / 12 | Chấm đường kính 64–76 px, số đậm |
| Nguồn, phạm vi, kỳ (chân trang) | 30–33 | 30 | 15 / 10 | Sans 400–500, tương phản 4,5:1; tối đa 2 dòng |

Quy tắc đi kèm thang:

- **Phân cấp bằng bước nhảy rõ, không bằng 2 px.** Tiêu đề panel phải lớn hơn
  thân ít nhất khoảng 12%, KPI chính gấp thân ít nhất ba lần. Nếu hai vai trò
  trông cùng cỡ, chúng đang cùng một cấp — gộp cấp hoặc nới bước nhảy.
- **Chiều cao dòng:** thân 1,30–1,38, chú thích và ô bảng 1,24–1,30, tiêu đề
  1,08–1,15. Dòng thân chật hơn 1,28 làm dấu tiếng Việt chồng tầng; rộng hơn
  1,42 thì đoạn văn rã thành các dòng rời.
- **Độ dài dòng thân:** khoảng 55–78 ký tự. Cột toàn chiều rộng trang gần như
  luôn quá dài cho đoạn phân tích; chia cột hoặc đặt chữ cạnh bằng chứng thay
  vì kéo dòng qua cả trang.
- **Độ đậm gánh một phần việc của cỡ.** Nhãn chart 36 px đậm đọc tốt hơn nhãn
  40 px mảnh màu xám. Không dùng weight 300 ở bất kỳ đâu trong thân báo cáo;
  weight 400 chỉ cho thân dài và chú thích trên nền sáng.
- **KPI nổi bật bằng cỡ, màu ngữ nghĩa và khoảng thở quanh nó**, không bằng
  badge, chip hay hộp viền. Đơn vị đi cùng số ("tỷ đồng", "%", "lần") không
  tách xuống dòng riêng nhỏ xíu.
- Số tiếng Việt giữ chấm phân cách nghìn, phẩy thập phân; không ngắt dòng
  giữa số, giữa số và đơn vị, hay giữa dấu trừ và số.

## 3. Tương phản theo bề mặt

Màu chữ được chọn **theo bề mặt nó ngồi trên**, không dùng một xám cho mọi
nền. Hệ bề mặt (trắng sạch cho thân báo cáo, panel nhạt tiết chế, panel đậm, ảnh) nằm
ở SKILL.md mục 5; bảng dưới đây gắn chữ vào từng bề mặt đó.

| Bề mặt | Văn bản chính | Văn bản phụ | Cấm |
|---|---|---|---|
| Trắng / panel nhạt | Charcoal hoặc xám đậm của palette (không đen thuần, không màu chủ đạo cho đoạn dài) | Xám đậm ấm/lạnh cùng họ bề mặt, vẫn đạt 4,5:1 | Xám nhạt kiểu (130,144,138) — chỉ khoảng 3:1 trên kem; màu nhấn sáng cho chữ nhỏ |
| Panel đậm | Kem/trắng ngà của palette | Bản nhạt của kem, kiểm 4,5:1 trên đúng màu panel | Trắng thuần chói, màu nhấn ấm cho đoạn văn, xám trung tính |
| Ảnh có scrim | Kem sáng trên scrim đủ đậm | Chỉ khi vùng chữ đã chốt trong Visual Brief | Bóng đổ chữ để cứu vùng sáng, hộp trắng mờ |
| Ô heatmap / khối chart | Đổi sáng–tối theo độ sáng của ô | — | Một màu chữ cho cả thang |
| Dải nhóm bảng, ô ma trận nhạt | Charcoal hoặc màu ngữ nghĩa bản đậm | Xám đậm đạt chuẩn trên đúng ô đó | Chữ màu nhấn trên nền nhấn nhạt cùng họ |

Ngưỡng đo bằng công thức tương phản WCAG (template có `contrast_ratio`):

- Thân, nhãn, chú thích, ô bảng, dòng nguồn: **tối thiểu 4,5:1**. Dòng nguồn
  không được miễn vì nó nhỏ — nhỏ cộng nhạt là đúng lỗi người đọc phàn nàn.
- Tiêu đề đậm, KPI lớn (từ khoảng 72 px canvas trở lên): tối thiểu 3:1, nhưng
  mục tiêu thực tế là 4,5:1 trở lên; 3:1 chỉ dành cho cụm nhấn màu trong tiêu
  đề serif lớn.
- Nét mang thông tin (đường tham chiếu, gạch chéo dự phóng, đường nối org
  chart, trục): tối thiểu khoảng 3:1 so với nền panel và đủ dày để sống ở
  1280 — đường chính 6–8 px, đường tham chiếu 4–5 px, lưới 2–3 px trên canvas.
  Lưới nhạt tới mức biến mất ở 1280 thì hoặc đậm lên, hoặc bỏ và dựa vào nhãn
  trực tiếp.

Màu nhấn vẫn theo ngành và vai trò ngữ nghĩa: màu doanh nghiệp cho kết luận,
màu nhấn cho catalyst/dự án, trung tính cho đối thủ và thị trường. **Đỏ chỉ
cho rủi ro, suy giảm, thiếu hụt và số âm** — không cho tiêu đề, không cho "điểm
nhấn", không cho trang trông đỡ nhạt. Mỗi màu nhấn cần hai bản: bản sáng để tô
hình, bản đậm để viết chữ nhỏ (ví dụ `FORECAST` và `FORECAST_TEXT` trong
template), vì màu tô cột đẹp gần như luôn trượt 4,5:1 khi thành chữ 34 px.

## 4. Ngân sách diện tích, padding và số từ

Chữ lớn hơn 30% cần đất thật. Đất lấy từ ba nguồn, theo đúng thứ tự này:
khoảng trắng không chức năng, padding thừa, và chữ trùng lặp. Không lấy từ cỡ
chữ, và không lấp khoảng trống bằng trang trí.

### Khoảng cách chuẩn trên canvas 3840

| Khoảng | Chuẩn | Ghi chú |
|---|---|---|
| Lề trang | 72–84 | Một giá trị cho cả deck; ảnh tràn mép được phá lề có chủ đích |
| Gutter giữa panel/cột | 36–48 | 64 trở lên chỉ khi hai cụm thật sự độc lập |
| Padding trong panel | 36–44 | Trên 52 là padding thừa, trừ panel đậm neo cần thở |
| Khoảng tiêu đề → nội dung | 32–48 | Tính từ dòng phụ, không từ hộp tiêu đề dự trữ |
| Khoảng trong cụm (tiêu đề chart → plot) | 20–28 | Đơn vị nằm cùng dòng tiêu đề chart khi vừa |
| Khoảng giữa các ý/bước | 24–36 | Tách ý bằng khoảng, không bằng đường kẻ mọi chỗ |
| Dải nguồn chân trang | 96 cao mặc định | Đủ hai dòng nguồn 31 px cộng lề dưới; dự trữ thật trong lưới, không đè lên panel. Trang chắc chắn một dòng mới thu dải, và phải truyền cùng con số đó cho QA |

Khoảng trắng có chức năng vẫn được bảo vệ: quanh KPI neo, quanh tiêu đề bìa,
giữa các cụm lập luận, vùng nghỉ của trang editorial. Khoảng trắng **không**
chức năng là phần còn lại sau khi nội dung kết thúc mà không ai quyết định:
dải trống dưới panel vì hai panel bị ép bằng chiều cao, plot co ở giữa panel
rộng, bảng loãng với hàng cao gấp đôi chữ. Bài kiểm tra nhanh: vùng trống
liền mạch nào vượt khoảng 6% diện tích nội dung, hoặc dải ngang trống cao hơn
khoảng 120 px trong thân trang, đều phải có lý do gọi tên được — không có lý
do thì đó là đất trả lại cho chữ và hình.

### Ngân sách diện tích theo họ trang

Tỷ lệ theo chiều cao vùng nội dung, là khoảng kiểm tra chứ không phải khuôn.
Trang nằm ngoài khoảng vẫn đạt nếu lý do nằm ở dữ liệu; trang nằm trong khoảng
vẫn hỏng nếu plot không dùng đất của nó.

| Họ trang | Tiêu đề + dòng phụ | Chữ phân tích | Bằng chứng / hình | Ghi chú |
|---|---|---|---|---|
| H phân tích chuẩn | 13–17% | 18–26% | 52–62% | Bằng chứng là phần lớn nhất; chữ trên không ăn quá một phần tư |
| K tài chính, L định giá | 13–17% | 12–20% | 58–68% | Hình lớn, cột "cách đọc" tính vào bằng chứng |
| Hình dẫn (C, E, G, I, ba lớp) | 12–16% | Chuỗi đọc + dải ý nghĩa 24–34% | Ảnh/sơ đồ 46–58% | Ảnh nhỏ đi để nhường chữ quá mức thì trang hết là hình dẫn |
| B tóm tắt, luận điểm | 12–16% | 30–45% | KPI + thang định giá 38–52% | KPI neo không bị ép thành hàng thẻ nhỏ |
| J dự án, D lịch sử | 12–16% | 14–22% | Timeline + vốn/tiến độ 56–68% | Nhiều mốc thì chia làn hoặc chia trang, xem mục 7 |
| Bảng số dày | 11–15% | 6–12% | Bảng 70–80% | Chữ dẫn ngắn; bảng dùng gần hết đất |
| M rủi ro | 13–17% | 26–38% | Ma trận/trigger 44–56% | Trigger card cần chữ đọc được hơn cần nhiều thẻ |

Trong panel chart, vùng plot (kể cả nhãn trực tiếp) nên chiếm ít nhất khoảng
72% chiều rộng và 66% chiều cao panel. Thấp hơn thường nghĩa là trục kéo quá
xa dữ liệu, chú giải rời ăn đất, hoặc panel được cấp đất theo thói quen chứ
không theo dữ liệu. Chart ít dữ liệu (ba cột) không phình để đạt tỷ lệ này; nó
nhận ít đất hơn ngay từ đầu và phần đất thừa đi cho phân tích sâu hơn.

### Số từ và số dòng tối đa

Đếm phần **chữ phân tích** — không tính nhãn chart, ô bảng, chú thích hạng mục
và dòng nguồn. Vượt ngân sách là tín hiệu biên tập, không phải tín hiệu thu nhỏ
chữ. Số từ tiếng Việt tính theo tiếng tách bằng khoảng trắng.

| Loại trang | Chữ phân tích tối đa | Cấu trúc dòng |
|---|---|---|
| A bìa | 35 từ toàn trang | Tên + một dòng định vị + ngày/đơn vị |
| B tóm tắt | 160 từ | 3–4 ý, mỗi ý tối đa 3 dòng |
| Luận điểm đầu tư | 240 từ | 3–4 trụ, mỗi trụ 45–60 từ, tối đa 5 dòng một trụ |
| C tổng quan, E cơ cấu | 120 từ | Chữ quanh hình; hình gánh chi tiết |
| D lịch sử | 30 từ một mốc | Tối đa khoảng 8 mốc có chữ đầy đủ một trang |
| F cổ đông, G chuỗi giá trị | 130 từ | Mỗi bước/nút tối đa 25 từ |
| H phân tích chuẩn | 150 từ (180 khi bằng chứng đơn giản) | 3–4 ý, mỗi ý 25–40 từ, tối đa 4 dòng một ý |
| I ngành, J dự án | 160 từ | Ý cơ chế tách khỏi mô tả; mô tả cắt trước |
| K tài chính, L định giá | 130 từ | Chữ nói cơ chế và giả định gánh kết quả, số nằm ở hình |
| M rủi ro | 180 từ | Mỗi rủi ro: cơ chế + ngưỡng + nguồn theo dõi, tối đa 45 từ |
| Bảng dày / phụ lục | 80 từ dẫn | Một đoạn "cách đọc", không bình luận từng hàng |
| Dải ý nghĩa (trang ba lớp) | 90 từ | 2–3 ý, mỗi ý tối đa 3 dòng |

Một ý vượt 4 dòng ở cỡ thân chuẩn thường là hai ý, hoặc một ý cộng phần lặp
lại số trong chart. Cắt phần lặp trước: văn bản nói cơ chế và hàm ý, biểu đồ
giữ số, bảng giữ chi tiết đối chiếu.

## 5. Khi nào biên tập, khi nào chia trang

Không bao giờ thu nhỏ chữ dưới sàn để ép khung. Thứ tự xử lý khi trang không
vừa, dừng ở bước đầu tiên giải quyết được:

1. **Thu hồi đất chết.** Padding trên 52, gutter 64+, dải trống dưới panel,
   plot co vì trục rộng, chú giải rời đổi thành nhãn trực tiếp, kicker lặp,
   chip và thẻ phụ. Bước này giải quyết phần lớn trang "chật" mà thật ra là
   trang lãng phí.
2. **Biên tập chữ.** Cắt câu lặp số trong hình, gộp ý trùng, rút tiêu đề về kết
   luận ngắn hơn, chuyển chi tiết tra cứu xuống bảng/phụ lục. Mục tiêu là cùng
   lập luận với ít từ hơn, không phải ít lập luận hơn.
3. **Chia lại đất theo trọng lượng.** Bằng chứng yếu nhận ít đất hơn, chart ba
   cột nhường cho chart gánh luận điểm, ảnh vật thể neo thu về đúng vai trò neo.
   50:50 không phải quyền lợi của panel thứ hai.
4. **Đổi dạng hình.** Bảng 4×3 thành thanh xếp hạng; giữ tối thiểu 2 đồ thị độc lập
   trên trang phân tích, căn chung kỳ nếu so sánh theo thời gian; chuỗi đọc 5 bước còn 4 bước thật.
5. **Chia trang.** Bắt buộc khi sau bốn bước trên vẫn còn một trong các dấu
   hiệu: chữ phải xuống dưới sàn; số từ vượt ngân sách loại trang quá khoảng
   20%; timeline quá khoảng 8 mốc có chữ hoặc nhãn mốc bắt đầu chồng; bảng
   quá khoảng 16–18 hàng số ở cỡ chuẩn; org chart quá ba tầng có chú thích;
   hai luận điểm độc lập cùng đòi bằng chứng riêng. Hai trang đọc tốt luôn
   thắng một trang đầy đủ mà phải zoom.

Chia trang thì mỗi trang con vẫn đủ bốn nhịp Claim–Evidence–Mechanism–
Implication ở mức của nó và có tiêu đề kết luận riêng. Không cắt cơ học một
trang thành "phần 1 / phần 2" với tiêu đề trùng nhau.

Ngược lại, trang **thừa** đất sau khi chữ đã ở cỡ mục tiêu cũng chưa xong.
Đất thừa đi cho, theo thứ tự: bằng chứng lớn hơn và nhãn đầy đủ hơn, một hình
phụ mang thông tin (vật thể neo, mốc tham chiếu, bóc tách đóng góp), phân tích
sâu hơn trong ngân sách từ, rồi mới tới khoảng thở có chủ đích. Không tăng
padding, không phình cột, không thêm trang trí để lấp.

## 6. QA hai độ phân giải

Mỗi trang qua QA ở **1920×1080 và 1280×720** trên bản xuất cuối cùng, toàn
trang, không zoom. 1920 là điều kiện đọc chính: toàn bộ lập luận, nhãn và số
phải đọc thoải mái. 1280 là điều kiện sàn: mọi thứ vẫn đọc được, dù chặt; thứ
duy nhất được phép "chỉ để tra cứu" ở 1280 là dòng nguồn và ô phụ lục dày, và
chúng vẫn không được vỡ nét. Lỗi tìm thấy ở một trong hai khổ đều tự sửa trước
khi xuất — chữ nhỏ, chồng lấn, chú thích bị cắt không bàn giao kèm giải thích.

### Phần tự động đo được

Code vẽ ghi lại hộp chữ (template: truyền `role=` cho `para`, hoặc gọi
`log_text`) và hộp panel/ảnh, rồi script xuất in báo cáo cho từng trang:

- **Sàn chữ:** mọi hộp chữ có vai trò, cỡ canvas và px hiệu dụng ở 1920/1280;
  bất kỳ hộp nào dưới sàn của vai trò nó là lỗi cứng. Chữ không ghi vai trò
  cũng là lỗi QA, vì không đo được thì không bảo đảm được.
- **Tràn và cắt:** hộp chữ vượt lề, vượt panel chứa nó, đè dải nguồn, hoặc
  dòng cuối bị cắt ở mép dưới. Kiểm bằng tọa độ hộp, không chờ mắt.
- **Chồng lấn:** cặp hộp chữ giao nhau quá vài px. Nhãn đặt có chủ đích trên
  hình (giá trị trên cột, % trên đường nối) giao với hình chứ không giao với
  chữ khác; chữ giao chữ gần như luôn là lỗi.
- **Tương phản:** `contrast_ratio(màu chữ, màu bề mặt)` cho từng cặp đã biết;
  chữ trên ảnh kiểm ở điểm sáng nhất dưới chữ theo `visual-brief-va-bia.md`.
- **Đất chết và bề mặt:** tỷ lệ trắng/nhạt/neo W/P/A theo `qa-checklist.md`,
  cộng vùng trống liền mạch lớn nhất suy từ hộp bố cục khi code có ghi hộp.
- **Thang chart:** trục không xa dữ liệu quá khoảng 15% mỗi phía; hai đại
  lượng lệch nhau hơn khoảng tám lần không chung thang; thanh từ 0.
- **Ngân sách từ:** đếm từ phần phân tích theo vai trò đã ghi, so với bảng ở
  mục 4.

Tự động bắt được cỡ, tọa độ và tỷ lệ. Nó không bắt được "đọc có mệt không".

### Phần xem bằng mắt

Render trang ở đúng 1920 và 1280 (thu nhỏ từ bản cuối, không vẽ lại), xem toàn
trang ở khoảng cách đọc laptop bình thường:

1. Ở 1920: đọc tiêu đề, một ý phân tích bất kỳ, nhãn trục nhỏ nhất và một ô
   bảng mà không nheo mắt hay tiến gần màn hình. Nếu phải chọn trang để thử,
   chọn trang dày nhất chương.
2. Ở 1280: nhãn năm, đơn vị, đường tham chiếu và chú thích hạng mục còn phân
   biệt được không? Gạch chéo dự phóng còn thấy là gạch chéo, hay thành vệt
   xám? Nét đứt còn là nét đứt?
3. Crop riêng mép dưới, vùng giáp dải kết luận và chân panel ở cả hai khổ —
   chồng chữ và chú thích bị cắt gần như luôn nằm ở đó.
4. Nhìn thumbnail/contact sheet: điểm nhìn đầu tiên có rõ không, KPI neo có
   thắng nhãn phụ không, trang có bề mặt neo thật không.
5. Đọc thử dấu tiếng Việt ở cỡ nhỏ nhất của trang: dấu chồng (ế, ộ, ữ) phải
   tách rõ khỏi dòng trên. Vỡ dấu ở 1280 thường là chiều cao dòng chật, không
   phải font hỏng.

Ghi kết quả QA hai khổ vào báo cáo xuất deck cùng bảng W/P/A. "Đã xem 1920"
không thay cho 1280, vì phần lớn lỗi nhãn chỉ lộ ở khổ nhỏ.

## 7. Lỗi thường gặp và cách sửa đúng

**Hai đại lượng lệch thang bị nén trên cùng chart.** Doanh thu và lợi nhuận
chung thang cột khi lệch nhau hơn khoảng tám lần biến lợi nhuận thành vệt ở
chân cột, rồi nhãn của nó bị thu nhỏ hoặc bỏ đi cho đỡ chồng. Đây là lỗi chọn
hình: tách hai panel chung trục thời gian, vẽ biên lợi nhuận thay mức, hoặc chỉ
số hóa về cùng gốc. Không trục thứ hai, không nhãn nhỏ hơn sàn để cứu thang sai.

**Trang dự án nhiều mốc tràn.** Timeline 12 mốc với chữ đầy đủ cho từng mốc sẽ
chồng nhãn ở 1280 dù ở 3840 trông vừa. Sửa theo thứ tự: gộp mốc phụ thành dải
giai đoạn, chỉ 6–8 mốc quyết định có chữ đầy đủ còn lại chỉ năm + tên ngắn,
tách làn pháp lý/xây dựng/dòng tiền khi mốc thuộc các loại khác nhau, và nếu
vẫn chật thì chia thành trang tiến độ + trang vốn/dòng tiền. Không xoay nhãn
45 độ, không thu nhỏ chữ mốc.

**Nhãn trục mất ở 1280.** Nhãn 28 px xám nhạt trên kem, lưới 1 px, nét đứt
tham chiếu mảnh: ở canvas đủ, ở 1280 biến mất. Sửa bằng sàn 34/33 px, xám đậm
đạt 4,5:1, nét theo chuẩn mục 3, và giảm số vạch trục thay vì giảm cỡ nhãn —
năm vạch đọc được thắng mười hai vạch mờ.

**Bảng loãng trong khi chữ đầu trang nhỏ.** Hàng bảng cao 90 px chứa chữ 34 px,
còn đoạn phân tích bị ép 5 dòng nhỏ. Thu hàng về khoảng 1,7–2,0 lần cỡ chữ ô,
trả đất cho chữ và tiêu đề nhóm; bảng vẫn thừa đất thì thêm cột hình hợp lệ
(mini-bar cùng đơn vị) hoặc cắt đất bảng cho cột "cách đọc".

**Panel bằng chiều cao vì thói quen.** Hai panel ép bằng nhau, panel ít dữ liệu
có dải trống dưới, panel nhiều dữ liệu phải thu nhỏ nhãn. Chia đất theo trọng
lượng bằng chứng, cho phép hai panel khác chiều cao khi lưới cho phép, hoặc gộp
thành một hình.

**Chú thích bị cắt ở mép dưới.** Dải nguồn và chú thích ảnh là thứ bị đè đầu
tiên khi trang chật. Dự trữ dải nguồn trong lưới từ đầu, kiểm tọa độ tự động,
và khi chật thì cắt nội dung phía trên chứ không ăn vào dải nguồn.

**KPI nhỏ dần theo số lượng.** Sáu KPI xếp một hàng, mỗi số co còn 64 px và
nhãn hai dòng nhỏ. Chọn một số neo thật, ba bốn số phụ, phần còn lại xuống bảng
hoặc chart. Nhiều KPI cùng cỡ trung bình nghĩa là trang chưa quyết định số nào
quan trọng.

**Chữ trắng trên màu nhấn sáng.** Nhãn trắng trên cột vàng/nhấn ấm thường chỉ
2–3:1. Đặt nhãn ngoài đầu thanh bằng charcoal, hoặc dùng bản đậm của màu nhấn
cho khối có chữ trong.

## 8. Quan hệ với phần còn lại của skill

- SKILL.md mục 5 giữ vai trò màu và hệ bề mặt; file này gắn thang chữ và tương
  phản vào các bề mặt đó.
- `loai-slide-A-M.md` quyết định hình và bố cục từng loại; ngân sách ở đây chỉ
  là khoảng kiểm tra cho các bố cục đó.
- `qa-checklist.md` là nơi chạy QA; ngưỡng chữ, hai độ phân giải và đất chết
  trong file này được kiểm ở đó cùng W/P/A và Financial QA.
- `templates/report_common.py` chứa hằng số `TYPE`, `TYPE_FLOOR`, `SPACE`,
  màu chữ theo bề mặt, `contrast_ratio` và ghi hộp chữ cho QA tự động. Sửa
  palette theo báo cáo thì giữ nguyên thang và kiểm lại tương phản của palette
  mới trước trang đầu tiên.

## Bổ sung 21/12/2026 — sau bản thử BSR v6

- **Cỡ chữ có mục tiêu, không chỉ có sàn.** Sàn chỉ chặn trường hợp tệ nhất; trang
  chạm sàn khắp nơi vẫn khó đọc. Thân phân tích nhắm 16px trở lên ở 1280×720, nhãn
  giá trị biểu đồ quanh 14px ở những trang cho phép. Nơi không đạt được thì ghi rõ
  trong QA kèm lý do mật độ, không lặng lẽ hạ chuẩn và không cắt giả định, lịch sử
  hay giới hạn mô hình để lấy chỗ. Với doanh nghiệp chu kỳ, năm đáy và năm đỉnh là
  bằng chứng, không phải phần đệm có thể bỏ.
- **Năm dở dang giữ vị trí trống trên trục.** Nhảy thẳng từ năm đầy đủ gần nhất sang
  năm dự phóng đầu tiên làm hai cột kề nhau trông cách nhau một năm. Để ô trống có
  viền đứt và ghi số lũy kế đã công bố; không vẽ cột cùng thang khi số dở dang đã
  vượt mọi năm đầy đủ, vì cột đó ngụ ý một so sánh cùng kỳ không tồn tại.
- **Quy trình vật chất ưu tiên một tranh liền mạch** khi tạo được asset đúng cơ chế,
  đánh số trên tranh và chú thích bên dưới. Tranh liền mạch thường nén khoảng cách
  thật, nên phải ghi rõ nó là sơ đồ nguyên lý chứ không phải bản đồ, và hạng mục
  chưa dựng xong không được vẽ như đã tồn tại.
- **Bỏ bóng và thẻ lồng không mang thông tin.** Phân nhóm do khoảng cách, căn hàng
  và phân cấp chữ đảm nhiệm. Thân báo cáo giữ nền trắng sạch:
  nền màu theo chương đã được thử thật và người dùng chê rối, nên màu chuyển
  hẳn vào điểm dữ liệu, ảnh quy trình và icon nét mảnh. QA không còn đánh rớt
  theo tỷ lệ trắng mà bắt trang thiếu điểm nhấn thật, kèm đọc thật ở 1920 và
  1280. Bìa ảnh tràn và trang luận điểm là hai chỗ duy nhất được giữ bề mặt đậm.
- **Cột dự phóng gạch chéo ở mọi biểu đồ**, kèm nhãn F và vạch đứt, để đọc được cả
  khi in đen trắng. Cột lịch sử có điểm nhấn ở kỳ gần nhất, phần còn lại trầm hơn.
- **Brief bìa chừa vùng chữ ngay từ đầu**: khoảng một nửa khung tối và yên, chủ thể
  ở nửa còn lại, chữ do code đặt vào sau. Không tạo ảnh đẹp rồi mới tìm chỗ cho
  tiêu đề.
- **Vector text là hướng dài hạn, không phải lời hứa của bản hiện tại.** Khi pipeline
  còn raster thì nói thẳng; trang mẫu SVG dùng để chứng minh khả thi và để giữ
  nguyên tắc chữ, trục, bảng là vector còn ảnh chỉ là raster.
- **Nguồn không được trỏ vòng tròn** về chính báo cáo hay bản trước của nó. Tổng mức
  đầu tư một dự án phải gọi đúng tên và đi kèm lịch giải ngân nếu có; nó không phải
  khoản tiền còn phải chi của một năm.
