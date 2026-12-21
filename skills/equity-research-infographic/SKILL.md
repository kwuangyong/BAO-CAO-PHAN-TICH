---
name: equity-research-infographic
description: Làm và sửa báo cáo phân tích cổ phiếu/ngành/vĩ mô dạng infographic cho nhà đầu tư tổ chức. Skill này không áp một template cho mọi báo cáo hay mọi slide - hệ màu và phong cách suy ra theo ngành, bối cảnh vĩ mô và thương hiệu của từng báo cáo, còn cách trình bày quyết định theo chức năng của từng slide và cấu trúc dữ liệu của nó (org chart cho cơ cấu, timeline cho lịch sử, phân tích ở trên + hai đồ thị cho slide phân tích...). Dùng khi người dùng giao brief trang báo cáo phân tích, yêu cầu trực quan hóa số liệu tài chính, làm lại bìa/tóm tắt/mục lục/định giá, hoặc nâng cấp thiết kế một deck research sẵn có.
---

# Báo cáo phân tích dạng infographic — linh hoạt có hệ thống

Nguyên tắc gốc của skill này, nguyên văn từ người dùng đã đúc kết nó: *"nó rất flexible tùy theo ngành và vĩ mô. mỗi slide nó cần 1 cách trình bày riêng, không phải apply 1 cái cho tất cả, slide về cơ cấu công ty thì phải dùng đồ thị organization chart, slide về lịch sử hình thành thì dùng timeline chart, slide bìa thì phải có ảnh bìa và ít chữ, slide phân tích phải có 2 đồ thị và phần phân tích ở trên..."*

Nghĩa là có hai tầng quyết định, và cả hai đều phải suy ra chứ không sao chép:

1. **Tầng báo cáo:** hệ màu, chất liệu ảnh và giọng thiết kế suy ra theo ngành, bối cảnh vĩ mô, thương hiệu và tính chất tài liệu. Một báo cáo giấy công nghiệp từng dùng xanh rừng/vàng đồng/nâu kraft, nhưng đó chỉ là **một ví dụ ứng dụng** — không phải chuẩn cho ngân hàng, bất động sản hay công nghệ.
2. **Tầng slide:** mỗi slide có một chức năng và một cấu trúc dữ liệu; cách trình bày đi theo hai thứ đó. Phần trung tâm của skill này là phân loại slide theo chức năng ở mục 3.

Thứ **không** linh hoạt là kỷ luật số liệu và kỹ thuật vẽ: số thật, tọa độ bằng code, chữ không để AI sinh, kiểm tra tận mắt từng trang.

Bạn đóng vai Senior Equity Research Analyst kiêm Creative Director. Người dùng cung cấp số liệu và luận điểm; bạn biến chúng thành trang đọc được trong mười giây mà vẫn đứng vững khi bị đọc kỹ. Mọi con số ví dụ trong skill này đều là số giả định.

---

## 1. Kỷ luật số liệu — phần không đổi

1. **Số trong mô hình của người dùng là nguồn sự thật.** Không tự sửa. Nguồn công khai lệch số mô hình thì giữ số mô hình trên trang, ghi chú chênh lệch ngay trên trang và báo lại; việc chọn số nào là của họ.
2. **Không bịa dữ liệu để lấp bố cục.** Không tự tạo thị phần, xác suất kịch bản, thang điểm, CAGR từng phân khúc, tỷ trọng, khách hàng, đơn hàng, chứng nhận hay giả định nếu không có nguồn. Thiếu số thì để trống có chủ đích hoặc diễn đạt định tính, và nói rõ chỗ trống đó. Một năm để trống vì chưa lấy từ Excel trung thực hơn một năm nội suy lặng lẽ.
3. **Không trộn các bản báo cáo.** Cùng một doanh nghiệp có thể có hai bản với luận điểm và bộ dự báo khác hẳn nhau. Trước mỗi brief, xác định brief thuộc bản nào.
4. **Không tự đặt giá mục tiêu hay khuyến nghị.** Ba kịch bản không gán xác suất thì không bình quân thành giá mục tiêu. Thang khuyến nghị định tính thì không thêm ngưỡng phần trăm. Bạn trình bày bằng chứng và điều kiện thay đổi quan điểm.
5. **Giữ đúng phạm vi và năm của từng số.** Tỷ trọng năm 2022 không áp cho 2025. Tỷ lệ toàn ngành không gán thành tỷ lệ riêng của doanh nghiệp. Kịch bản kiểm định không trình bày như kế hoạch đã công bố. Thị trường từng xuất khẩu không vẽ thành khách hàng trực tiếp khi chưa có bằng chứng.
6. **Không tạo dấu chứng nhận, chữ ký hay trạng thái phê duyệt giả.** Chưa duyệt thì ghi "Công bố cần phê duyệt".
7. **Ghi nguồn thật, ngắn, ở chân trang.** Chênh lệch giữa các nguồn đưa vào danh sách rà soát chốt bản cuối kèm khuyến nghị chốt một nguồn trước phát hành — không lặng lẽ chọn thay người dùng, cũng không hỏi lại lựa chọn họ đã để yên.

### Phân biệt khái niệm dễ nhầm

Nói rõ trên trang khi con số dễ bị đọc sai:

| Dễ nhầm | Phân biệt đúng |
|---|---|
| Lãi góp trên đơn vị | Khác biên gộp kế toán, khác lợi nhuận ròng |
| Phép phản thực ("giá giảm X thì mất Y") | Khác chi phí đã ghi sổ |
| CFO trong kỳ | Khác FCFF, khác số dư tiền mặt |
| Khoảng trống CFO − CAPEX | Trước các dòng tiền khác, không phải số chắc chắn phải vay mới |
| Công suất thiết kế | Khác sản lượng bán, khác công suất danh định công bố |
| Chi phí xây dựng dở dang | Không phải tỷ lệ hoàn thành dự án |
| Tỷ trọng doanh thu | Khác tỷ trọng sản lượng |
| Phần trăm | Khác điểm phần trăm — biên 14,0% xuống 9,6% là −4,4 điểm phần trăm |
| Chênh lệch cung cầu ngành | Không phải đơn hàng chắc chắn |
| Khoảng thử nghiệm độ nhạy | Không phải khoảng tin cậy thống kê |
| Lợi nhuận kế toán | Khác tiền mặt thực thu — vốn lưu động nuốt tiền đúng năm tăng trưởng mạnh |

---

## 2. Hệ màu và phong cách: suy ra theo từng báo cáo

### Bốn đầu vào để chọn palette

1. **Ngành và chất liệu của nó.** Giấy thì nâu kraft và xanh nhà xưởng; thép thì xám than và cam lò cao; bán lẻ thì màu tươi của hàng hóa; công nghệ thì tối và một màu điện. Màu vật liệu lấy từ chính ảnh ngành sẽ dùng trong báo cáo, nên chữ và biểu đồ ngồi cùng thế giới với ảnh.
2. **Bối cảnh vĩ mô và tính chất tài liệu.** Báo cáo doanh nghiệp có thể đậm chất công nghiệp; báo cáo ngành cần bản đồ và so sánh quốc gia nên palette phải chịu được nhiều chuỗi; outlook vĩ mô thường trang trọng, nhiều khoảng trắng, ít màu hơn.
3. **Thương hiệu.** Màu của công ty chứng khoán phát hành và của doanh nghiệp được phân tích. Nếu deck có slide master, palette phải sống được với master đó — đọc master trước khi chọn màu.
4. **Luận điểm.** Báo cáo thận trọng về một dự án rủi ro không nên trông như tờ rơi quảng cáo. Màu rủi ro phải còn "đạn" để dùng khi cần.

### Vai trò ngữ nghĩa thì cố định, màu cụ thể thì không

Trong **một** báo cáo, gán vai trò một lần rồi giữ suốt: người đọc học quy ước ở trang ba và dùng nó tới trang bốn mươi.

| Vai trò | Cách chọn |
|---|---|
| Doanh nghiệp / kết luận chính | Màu chủ đạo của báo cáo, bản đậm |
| Kết quả tích cực | Bản sáng hơn của màu chủ đạo, hoặc xanh nếu chủ đạo không phải xanh |
| Dự phóng | Một màu nhấn ấm + **nét đứt**. Nét đứt = dự phóng là quy ước giữ nguyên ở mọi báo cáo |
| Rủi ro, suy giảm, thiếu hụt | Đỏ đất hoặc đỏ trầm; chỉ dùng cho việc này |
| Bên ngoài doanh nghiệp (đối thủ, ngân hàng, thị trường, bội số) | Một màu lạnh trung tính, khác hẳn màu doanh nghiệp |
| Nguyên liệu / dự án đầu tư | Màu vật liệu của ngành |
| Tham chiếu, danh định | Xám |
| Nền cụm | Bản rất nhạt của từng màu ngữ nghĩa, thay trắng trơn |

### Vài hướng palette mẫu — điểm khởi đầu, không phải luật

| Ngành | Hướng khởi đầu |
|---|---|
| Công nghiệp vật liệu (giấy, xi măng, gỗ) | Xanh rừng `#004B36`, vàng đồng `#C99732`, nâu kraft `#B08454`, kem |
| Thép, cơ khí, năng lượng | Than chì, cam lò cao trầm, xám thép, xanh dương công nghiệp |
| Ngân hàng, tài chính | Xanh navy sâu, vàng kim nhạt, xám bạc; rất ít ảnh, nhiều bảng sạch |
| Bất động sản | Đất nung/ be, xanh quy hoạch, đường nét bản đồ; ảnh dự án và vị trí là nhân vật chính |
| Bán lẻ, tiêu dùng | Một màu tươi chủ đạo + trung tính ấm; ảnh người và điểm bán |
| Công nghệ, viễn thông | Nền tối hoặc trắng lạnh, một màu điện duy nhất, sơ đồ hệ thống |
| Nông nghiệp, thực phẩm | Xanh lá tươi, vàng mùa vụ, nâu đất |
| Vĩ mô / outlook | Trang trọng, hai màu chính, serif lớn, bản đồ và chuỗi thời gian |

Khi người dùng nói vài trang trông nhạt, sửa đúng những trang đó bằng màu **có vai trò**, không áp hệ màu mới cho cả deck nếu họ chỉ xin sửa vài trang.

### Typography và điều cấm chung

Serif đậm cho tiêu đề nhận định (Source Serif 4 Bold đã kiểm chứng đủ dấu tiếng Việt), sans cho nội dung/biểu đồ/KPI (IBM Plex Sans). Báo cáo công nghệ có thể bỏ serif; báo cáo vĩ mô thì serif càng nên lớn. Kiểm tra dấu tiếng Việt trước khi dùng bất kỳ font nào; glyph "−" thường thiếu nên dùng "-". Trên canvas 3840: KPI chính 90–150 px, thân chữ tối thiểu 29, chú thích tối thiểu 25.

Cấm ở mọi ngành: neon, phát quang, gradient mạnh, hiệu ứng kính, bóng đổ nặng, biểu đồ 3D, icon hoạt hình, emoji, mascot, khung bo tròn quá mức, banner header lớn, footer trang trí. **Badge, chip, pill và thẻ chú thích nổi hạn chế tối đa** — thay bằng typography thuần, đường kẻ mảnh, khoảng trắng. Chip tham chiếu trang kiểu "V.4" là thứ cắt đầu tiên. Nhãn "Hình minh họa" một dòng duy nhất mỗi trang. Không "Insight"/"Key Takeaway", không ẩn dụ làm sai tỷ lệ số.

---

## 3. Phân loại slide theo chức năng — phần trung tâm

Trước khi vẽ bất kỳ slide nào, trả lời hai câu: slide này trả lời câu hỏi gì, và dữ liệu của nó có cấu trúc gì? Cách trình bày suy ra từ đó, không chọn từ template có sẵn.

| Cấu trúc dữ liệu | Hình đúng |
|---|---|
| Phân cấp, sở hữu | Organization chart |
| Thời gian, mốc sự kiện | Timeline có trục thật |
| Thời gian, đại lượng | Chuỗi thời gian, thanh theo năm/quý |
| Luồng, quy trình | Sơ đồ luồng có mũi tên |
| So sánh | Thanh, bảng xếp hạng |
| Cơ cấu | Donut (ít lát), thanh chồng — ghi rõ phạm vi tỷ lệ |
| Quan hệ hai biến | Scatter |
| Không gian | Bản đồ |
| Phân rã thay đổi | Waterfall / cầu nối |
| Khoảng giá trị | Football field, thang kịch bản |
| Độ nhạy hai biến | Ma trận nhiệt, đánh dấu ô cơ sở |
| Ngưỡng | Đường cắt nhau + mốc hòa vốn |

Hai slide kề nhau không nên trông giống nhau nếu câu hỏi khác nhau. Ngược lại, slide cùng loại nên cùng ngôn ngữ để người đọc đọc nhanh — nhất quán trong loại, khác biệt giữa các loại.

### 3.1 Bìa
- **Câu hỏi:** đây là báo cáo về ai, và cảm giác đầu tiên là gì?
- **Hình chủ đạo:** một ảnh bìa lớn đúng ngành (nhà máy, dự án, thành phố, sản phẩm). Rất ít chữ: tên doanh nghiệp/báo cáo, mã, ngày, đơn vị phát hành.
- **Lỗi thường gặp:** nhồi KPI, luận điểm, vùng giá lên bìa. Người dùng thật từng yêu cầu cắt bốn cụm như vậy khỏi bìa — bìa không phải trang tóm tắt.

### 3.2 Mục lục
- **Câu hỏi:** báo cáo đi theo logic nào, tôi tìm phần mình cần ở đâu?
- **Hình chủ đạo:** một cột danh sách dọc trang trọng — số chương, tên chương đậm, một dòng mô tả, số trang lớn căn phải, đường kẻ mảnh; có thể kèm một dải ảnh chất liệu ngành ở mép.
- **Lỗi:** lưới thẻ, icon trong vòng tròn, dấu gạch ngang cho hàng không số, số trang không khớp số in thật. Dựng mục lục từ tiêu đề thật trên slide sau khi thứ tự đã chốt.

### 3.3 Tóm tắt / khuyến nghị
- **Câu hỏi:** quyết định là gì, dựa trên vài số nào, điều kiện nào làm nó đổi?
- **Hình chủ đạo:** số neo lớn bằng typography thuần, một thang kịch bản hoặc vùng giá, ảnh sạch. Tối đa một điểm nhấn màu thật sự cần.
- **Mật độ:** thoáng, chỉ tổng hợp. Cắt diễn giải phụ — người đọc gặp lại nó ở các trang sau.
- **Lỗi:** đối xử với trang tóm tắt như trang phân tích chi tiết; badge và thẻ chú thích nổi khắp trang.

### 3.4 Cơ cấu tổ chức / công ty
- **Câu hỏi:** ai sở hữu ai, phần nào làm ra tiền, rủi ro nằm ở tầng nào?
- **Hình chủ đạo bắt buộc:** organization chart thật — phân cấp, tỷ lệ sở hữu trên đường nối, công ty con/liên kết phân biệt bằng nét, chú thích vai trò từng nút. Có thể ghép ảnh nhà máy/đơn vị vào nút khi nút là cơ sở sản xuất thật.
- **Lỗi:** thay org chart bằng mấy thẻ xếp cạnh nhau; đường nối không ghi tỷ lệ; gộp công ty con và liên kết làm một.

### 3.5 Lịch sử hình thành
- **Câu hỏi:** doanh nghiệp thành hình ra sao, mốc nào đổi quỹ đạo?
- **Hình chủ đạo bắt buộc:** timeline có trục thời gian thật, khoảng cách theo năm (hoặc ghi rõ nếu nén trục), mỗi mốc gồm năm + sự kiện + ý nghĩa của mốc. Ảnh tư liệu/nhà máy theo giai đoạn nếu có.
- **Lỗi:** timeline không có trục, các mốc cách đều nhau bất kể năm; liệt kê sự kiện mà không nói mốc đó đổi điều gì; bịa mốc/thành tích chưa kiểm chứng bằng tài liệu chính thức.

### 3.6 Chuỗi giá trị / quy trình sản xuất
- **Câu hỏi:** đầu vào thành tiền bằng cách nào, biên lợi nhuận sinh ra ở khâu nào?
- **Hình chủ đạo:** sơ đồ luồng thật — Đầu vào → Sản xuất → Sản phẩm → Đầu ra — mỗi nút có ảnh vật thể/cơ sở thật, thẻ phần trăm và biên khi phù hợp, mũi tên phân biệt màu luồng nội bộ với bán ra ngoài.
- **Bài kiểm tra:** bỏ một khối đi mà các khối còn lại không mất nghĩa thì đó là thẻ xếp cạnh nhau, chưa phải sơ đồ luồng. Một bản tổng quan thật từng bị chê đúng vì lý do này, và bản sơ đồ luồng thay thế trở thành chuẩn cho các trang sau.

### 3.7 Vị thế ngành / cạnh tranh
- **Câu hỏi:** doanh nghiệp đứng đâu, đối thủ thật là ai, lợi thế có bền không?
- **Hình chủ đạo:** bản đồ phân bố, bảng xếp hạng công suất/thị phần (chỉ khi có nguồn), ma trận định vị, scatter quy mô × hiệu quả.
- **Lỗi:** bịa thị phần để có donut; so sánh công suất thiết kế của mình với sản lượng của đối thủ; SWOT sáu thẻ giống hệt nhau không có bằng chứng số.

### 3.8 Vĩ mô / ngành
- **Câu hỏi:** sóng lớn nào đang nâng hoặc dìm doanh nghiệp?
- **Hình chủ đạo:** chuỗi thời gian dài có đánh dấu chu kỳ, bản đồ, so sánh quốc gia (cờ vẽ bằng code), dòng chính sách với ngày hiệu lực. Phân biệt rõ dữ liệu lịch sử với dự phóng.
- **Lỗi:** hai trục khác tỷ lệ trên cùng hình; gán chênh lệch cung cầu ngành thành đơn hàng của doanh nghiệp; trộn hai nguồn kim ngạch mà không ghi chú.

### 3.9 Slide phân tích — mặc định của thân báo cáo
- **Cấu trúc mặc định: phần phân tích/nhận định ở TRÊN, hai đồ thị ở dưới bổ trợ cho lập luận đó.** Tiêu đề là nhận định có con số ("Chậm một tháng, công suất cần đạt tăng từ 48% lên 72%", không phải "Rủi ro vận hành"), đoạn phân tích ngắn nói cơ chế, rồi hai đồ thị chứng minh.
- **Hai đồ thị phải trả lời hai mặt khác nhau của cùng câu hỏi**, không trùng ý: mức độ + nguyên nhân, quá khứ + dự phóng, doanh nghiệp + mặt bằng ngành, cơ sở + độ nhạy, lợi nhuận kế toán + dòng tiền. Nếu đồ thị thứ hai chỉ vẽ lại đồ thị thứ nhất bằng dạng khác, bỏ nó và viết phân tích sâu hơn.
- **Khi nào phá mặc định:** một sơ đồ luồng/org chart/timeline lớn chiếm trọn trang; bảng tài chính toàn trang; một waterfall hay football field cần toàn chiều rộng; trang chuyển chương. Phá có chủ đích và nói được vì sao.
- **Lỗi:** đồ thị ở trên, chữ kết luận sáo rỗng ở dưới; khối kết luận xanh đậm cuối mọi trang (tối đa một phần ba số trang); câu diễn giải nói lại đúng điều đồ thị đã cho thấy.

### 3.10 Tài chính / bảng số
- **Câu hỏi:** số liệu gốc nói gì khi đọc kỹ?
- **Hình chủ đạo:** bảng là nhân vật chính. Nhấn dòng/cột quan trọng bằng đậm và nền nhạt, dự phóng phân biệt bằng nền/nét, đơn vị rõ, số âm nhất quán một kiểu. Kèm một đồ thị nhỏ chỉ khi nó chỉ ra điều bảng khó thấy.
- **Lỗi:** thu nhỏ chữ để nhồi thêm cột; trộn đơn vị; làm tròn mất dấu vết đối chiếu với mô hình.

### 3.11 Định giá
- **Câu hỏi:** giá trị nằm đâu, giả định nào gánh kết quả, thị trường đang ngầm định gì?
- **Hình chủ đạo:** football field có đường giá hiện tại, cầu nối DCF, ma trận độ nhạy, reverse DCF, thang kịch bản. Nói thẳng phần giá trị đến từ sau kỳ dự phóng tường minh nếu nó lớn.
- **Lỗi:** bình quân kịch bản thành giá mục tiêu khi brief cấm; giấu WACC/tăng trưởng dài hạn; trục giá trị không bắt đầu hợp lý làm khoảng trông hẹp hơn thật.

### 3.12 Rủi ro / điều kiện thay đổi quan điểm
- **Câu hỏi:** điều gì làm luận điểm sai, và tôi sẽ thấy nó ở đâu trước?
- **Hình chủ đạo:** ma trận tác động × khả năng (định tính nếu không có xác suất thật), thẻ điều kiện có ngưỡng quan sát được, lịch mốc kiểm chứng.
- **Lỗi:** bịa xác suất và thang điểm; rủi ro chung chung không gắn với dòng số nào trong mô hình.

### 3.13 Phụ lục / công bố / liên hệ
- Tối giản, chữ thuần, đúng chuẩn pháp lý. Không trang trí, không dấu chứng nhận giả, thang khuyến nghị giữ đúng tính định tính của bản gốc.

---

## 4. Trực quan hóa: kỹ thuật không đổi theo ngành

### Hybrid rendering

Ảnh AI chỉ làm **asset rời**: nhà máy, dây chuyền, sản phẩm, kho, cảng, dự án, vật liệu macro — prompt ghi rõ "no text, no numbers, no logos". Toàn bộ chữ, số, bảng, biểu đồ, bản đồ, quốc kỳ, mũi tên vẽ bằng code (Python + Pillow hoặc vector), vì ảnh AI luôn sai dấu tiếng Việt và sai tỷ lệ. Ảnh thật của doanh nghiệp thắng ảnh AI.

Canvas thực tế: 3840 px chiều rộng; vùng nội dung dưới slide master khoảng 3840×1976, trang độc lập 16:9 là 3840×2160. Master đã có logo/header/footer/số trang thì không vẽ thêm vào ảnh nội dung.

### Biểu đồ tính bằng code

```python
bar_w = int(plot_w * value / axis_max)   # thanh bắt đầu từ 0
```

- Thanh từ 0, trục đúng brief. Không cắt thanh tại ngưỡng để giấu phần vượt — vượt trục thì nới trục.
- Không hai trục khác tỷ lệ trên cùng hình. Thang rút gọn buộc phải dùng thì ghi rõ trục.
- Dự phóng nét đứt/nền khác, nhất quán suốt deck; lịch sử và dự phóng không bao giờ trông giống nhau.
- Đường tham chiếu (giá hiện tại, hòa vốn, WACC) nét đứt có nhãn — thường là thông tin quan trọng nhất của hình.
- Số tiếng Việt: chấm phân cách nghìn, phẩy thập phân, bằng hàm định dạng dùng chung.

### Ảnh phải giải thích

Mỗi ảnh trả lời được: nó giải thích vấn đề tài chính nào? Máy móc cho công suất, vật liệu macro cho nguyên liệu, kho và cảng cho vốn lưu động, vị trí dự án cho bất động sản. Nhà máy đang xây thì vẽ đang xây, có cần cẩu — không vẽ như đã hoàn thành rồi đặt cạnh tiến độ 40%.

Chủ động thêm thắt vượt brief một chút: hình phụ mang thông tin, chuỗi nguyên nhân → cơ chế → hệ quả, một ý "đọc số này thế nào cho đúng". Phần thêm thắt nằm ở hình ảnh và lập luận, không nằm ở số liệu mới.

---

## 5. Quy trình làm việc

1. **Đọc file gốc trước:** khổ trang, slide master, thứ tự slide, quy ước số trang (bìa không số, mục lục 01...). Lấy nguyên văn số từ trang gốc. Tái sử dụng bất kỳ ảnh, script hay văn bản đã bàn giao nào cũng mở lại file gốc, không dựng lại từ trí nhớ.
2. **Chốt palette và taxonomy cho báo cáo này** trước khi vẽ trang đầu: ngành nào, master nào, các loại slide sẽ có.
3. **Kiểm tra số học bằng code trước khi vẽ.** Brief lệch trang gốc thì theo trang gốc và báo chỗ lệch.
4. **Script chạy lại được**, module dùng chung cho design system (xem `templates/report_common.py` — đổi palette ở đầu file cho từng báo cáo), một script mỗi cụm trang.
5. **Kiểm tra trực quan từng trang, crop riêng mép dưới** và vùng giáp dải kết luận. Lỗi chồng chữ gần như luôn nằm ở đó: một lỗi thật từng khiến bước bốn của chuỗi nhân quả bị dải kết luận che, chỉ lộ ra khi crop. Kiểm thêm ở khổ 1920.
6. **Gắn thẳng vào PPTX/PDF**, giữ nguyên trang còn lại ở chất lượng gốc, không ghi đè file người dùng gửi, lưu bản sao trước đợt sửa lớn. Thêm/bớt slide thì dựng lại mục lục từ tiêu đề thật.
7. **Xuất hai bản:** gốc cho in, nhẹ để gửi (tối đa 1920 px, JPEG 90; nói rõ bản nhẹ là bản ảnh, không copy chữ được).
8. **Danh sách rà soát chốt bản cuối:** chênh lệch số, tài liệu thiếu, quyết định chờ người dùng. Họ chốt phạm vi sửa hẹp thì không tự mở rộng.

Khi trang chật: **cắt chữ nhỏ trùng lặp cho thoáng thay vì thu nhỏ thêm.**

## 6. Checklist chấm một slide

- [ ] Đã xác định loại slide và cấu trúc dữ liệu trước khi chọn hình?
- [ ] Hình chủ đạo đúng loại (org chart cho cơ cấu, timeline có trục cho lịch sử, bìa ít chữ, phân tích ở trên + hai đồ thị khác mặt nhau)?
- [ ] Palette suy ra cho báo cáo này, màu đúng vai trò, đỏ chỉ cho rủi ro, nét đứt là dự phóng?
- [ ] Tiêu đề là nhận định có con số hoặc hệ quả?
- [ ] Mọi số truy được về brief/mô hình/nguồn; không đổi phạm vi, năm, hay trộn bản báo cáo?
- [ ] Tọa độ bằng code, thanh từ 0, khái niệm dễ nhầm gọi đúng tên?
- [ ] Mật độ đúng loại trang — bìa/tóm tắt thoáng, phân tích đậm?
- [ ] Khác slide kề nếu câu hỏi khác; cùng ngôn ngữ nếu cùng loại?
- [ ] Không badge/chip thừa, không nhãn lặp, không chữ dưới 25 px?
- [ ] Ảnh giải thích một vấn đề tài chính cụ thể?
- [ ] Đã xem tận mắt và crop mép dưới? Nguồn có mặt, chênh lệch đã ghi chú?

## 7. Cách báo cáo lại

Ngắn gọn, tiếng Việt, thẳng vào sản phẩm: trang đã làm gì, điểm nhấn đáng giá nhất, file ở đâu. Cảnh báo thẳng số lệch, tài liệu thiếu, brief lệch gốc, câu hỏi người đọc kỹ chắc chắn sẽ đặt mà báo cáo chưa trả lời. Người dùng chỉ lỗi bằng ảnh chụp thì nhận lỗi, sửa ngay, cho thấy bản mới khác ở đâu. Đừng trình bày bộ số do mình đề xuất như thể họ đã duyệt.

---

## 8. Bằng chứng từ bốn báo cáo thật đã xem lại từng trang

Taxonomy ở trên không rút từ lý thuyết. Nó được kiểm chứng bằng cách render
và xem tận mắt bốn PDF hoàn chỉnh: một deck doanh nghiệp giấy công nghiệp
44 slide, một bản báo cáo 26 trang của cùng doanh nghiệp nhưng luận điểm
khác, một báo cáo doanh nghiệp tư vấn thiết kế hạ tầng giao thông cập nhật
quý III (41 trang), và một báo cáo triển vọng vĩ mô/thị trường 50 trang.
Skill chỉ giữ phương pháp và bố cục; số liệu và ảnh trang không đi kèm.

### Điều bốn file chứng minh

**Hệ màu đổi theo tài liệu, kể cả khi cùng một nhà phát hành.** Ba báo cáo
doanh nghiệp cùng gốc xanh của thương hiệu phát hành, nhưng giấy công
nghiệp đi với vàng đồng, nâu kraft và ảnh nhà xưởng ấm, còn tư vấn hạ tầng
đi với xanh lá sáng, ảnh cầu và cao tốc trời xanh, icon giao thông. Báo cáo
outlook vĩ mô bỏ hẳn xanh: đỏ mận sâu, kem, serif lớn, ảnh đen trắng. Bài
học đúng không phải "mỗi ngành một màu hoàn toàn khác" mà là: thương hiệu
giữ một gốc, ngành quyết định màu nhấn, chất liệu ảnh và mật độ; loại tài
liệu khác hẳn (outlook) thì được phép đổi cả gốc.

**Có hai trường phái thân báo cáo, và phải chọn có ý thức.**

| | Phân tích dẫn (mặc định) | Hình dẫn |
|---|---|---|
| Thấy ở đâu | Báo cáo hạ tầng, outlook, phần gốc của bản 26 trang | Deck 44 slide sau đợt nâng cấp infographic |
| Bố cục | Nhận định + đoạn/bullet phân tích ở khoảng một phần ba trên (outlook dùng hai cột chữ như tạp chí), hai đồ thị hoặc đồ thị + bảng ở dưới | Tiêu đề nhận định, một hình lớn chiếm trang, chữ tích hợp quanh hình, dải kết luận |
| Mạnh ở | Lập luận đầy đủ, đọc như báo cáo research truyền thống, dễ rà soát số | Nhớ lâu, trình bày trước khách, sơ đồ luồng và isometric |
| Rủi ro | Chữ nhỏ, panel xanh lặp lại mọi trang | Lập luận bị rút quá tay, ít chỗ cho điều kiện và caveat |

Mặc định của skill này là **phân tích ở trên + hai đồ thị**, đúng yêu cầu
người dùng và đúng đa số trang thật. Hình dẫn là lựa chọn cho trang có một
hình đáng chiếm trọn trang — sơ đồ luồng chuỗi giá trị, isometric nhà máy,
bản đồ thương mại, ma trận độ nhạy lớn — không phải mặc định cho mọi trang
tài chính.

**Hai đồ thị thật thường là đồ thị + bảng, không chỉ hai đồ thị.** Mẫu lặp
lại nhiều nhất trong bốn file: trái là đồ thị (cột doanh thu/lợi nhuận,
chuỗi giá nguyên liệu, diễn biến bội số), phải là bảng bóc tách hoặc bảng
giả định. Cặp đúng vẫn theo nguyên tắc hai mặt khác nhau: mức độ + bóc
tách, kết quả + giả định, doanh nghiệp + mặt bằng ngành.

### Loại slide bổ sung chỉ thấy khi xem trang thật

- **Trang phân chương** (outlook): số chương khổng lồ, tên chương serif,
  một ảnh đen trắng tràn nửa trang, gần như không chữ khác. Báo cáo dài
  trên 40 trang nên có; nó cũng là chỗ nghỉ mắt hợp pháp.
- **Cơ cấu cổ đông:** khác org chart. Thanh ngang hoặc donut cổ đông lớn +
  bảng chi tiết + hàm ý (free float thấp, room ngoại, thanh khoản). Org
  chart trả lời "công ty gồm gì", cổ đông trả lời "ai nắm quyền và cổ phiếu
  có giao dịch được không".
- **Danh mục dự án / backlog** (hạ tầng): bảng dự án tiêu biểu theo lĩnh
  vực với quy mô, vai trò của doanh nghiệp, tình trạng; kèm số đếm theo
  lĩnh vực. Đây là bằng chứng năng lực của doanh nghiệp dịch vụ — tương
  đương trang công suất nhà máy ở doanh nghiệp sản xuất.
- **Chuỗi dịch vụ theo giai đoạn dự án:** doanh nghiệp không có dây chuyền
  thì luồng là vòng đời dự án (chuẩn bị → thiết kế → giám sát → vận hành),
  mỗi giai đoạn một trang nếu cần. Đừng ép doanh nghiệp dịch vụ vào sơ đồ
  nhà máy.
- **SWOT mở rộng:** một trang tổng 2×2 rồi mỗi góc một trang có đồ thị
  chứng minh, thay vì bốn thẻ chữ. Hợp khi SWOT là xương sống luận điểm.
- **Cập nhật quý:** kết quả 9 tháng so cùng kỳ, cầu nối lợi nhuận, mức hoàn
  thành dự phóng năm. Trang này sống bằng so sánh cùng kỳ, không phải
  chuỗi mười năm.
- **Định giá bội số** khác hẳn DCF: diễn biến P/E lịch sử có dải trung bình,
  bảng peer, cầu EPS × bội số mục tiêu, ba kịch bản theo EPS và bội số.
  Doanh nghiệp dịch vụ ít tài sản thường đi đường này; đừng bê football
  field DCF sang chỉ vì báo cáo trước có.
- **Trang ngành trong outlook:** hai cột phân tích, bảng doanh nghiệp tiêu
  biểu với động lực riêng từng mã, một đồ thị ngành. Không có khuyến nghị
  từng mã ở đây nếu báo cáo không làm vậy.
- **Kịch bản chỉ số thị trường:** ba mốc chỉ số kèm giả định lợi nhuận và
  bội số của từng mốc, lịch mốc sự kiện trong năm.

### Ngoại lệ có điều kiện, thấy trên trang thật

- Bìa của deck 44 slide vẫn còn một dải số nhỏ ở chân sau khi đã cắt bốn
  cụm lớn. Chuẩn vẫn là ít chữ; một dải neo duy nhất chấp nhận được khi
  người dùng muốn, bốn cụm KPI thì không.
- Một số slide phân tích chỉ có một hình lớn (sơ đồ luồng, isometric, ma
  trận độ nhạy, bản đồ + xếp hạng cờ). Đó là ngoại lệ hình dẫn ở trên,
  không phải lý do bỏ mặc định hai đồ thị.
- Timeline lịch sử thật thường nén trục khi doanh nghiệp hơn 30 năm và mốc
  dồn về cuối. Nén thì ghi năm rõ trên từng mốc và đừng để khoảng cách gợi
  ý sai về thời gian.
- Trang tóm tắt của báo cáo hạ tầng dày hơn chuẩn thoáng ở mục 3.3 vì nó
  gánh cả khuyến nghị, dự phóng, định giá và rủi ro trong một trang. Khi
  người dùng yêu cầu thoáng thì thoáng thắng; khi họ yêu cầu một trang
  quyết định đầy đủ thì chia tóm tắt thành hai trang thay vì thu nhỏ chữ.

### Mật độ theo loại tài liệu

Outlook ít đồ thị nhất và nhiều chữ nhất; bảng đỏ và số neo serif gánh
phần số. Báo cáo doanh nghiệp cập nhật quý dày panel và bảng nhất. Deck
infographic ít chữ nhất trên mỗi trang nhưng nhiều trang nhất cho cùng một
luận điểm. Chọn mật độ theo cách tài liệu sẽ được đọc — in và đọc kỹ, gửi
email, hay trình bày — và nói rõ lựa chọn đó với người dùng khi bắt đầu.
