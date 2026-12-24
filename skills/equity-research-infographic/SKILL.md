---
name: equity-research-infographic
description: Làm và sửa báo cáo phân tích cổ phiếu/ngành/vĩ mô dạng infographic cho nhà đầu tư tổ chức, theo hệ thống thiết kế thích ứng chứ không theo template cố định. Trước mỗi báo cáo, agent xây Sector Profile theo ngành và mô hình kinh doanh; trước mỗi slide, nó trả lời tám câu hỏi thiết kế rồi mới chọn loại trực quan hóa (org chart, timeline, chuỗi giá trị, phân tích trên + bằng chứng dưới, football field, trigger card...) và bố cục trên lưới 12 cột. Bìa bắt buộc hòa ảnh trực tiếp vào background bằng gradient/masking, không dán khung ảnh lên nền. Dùng khi người dùng giao brief trang báo cáo phân tích, gọi một mã để dựng báo cáo, yêu cầu trực quan hóa số liệu tài chính, làm lại bìa/tóm tắt/mục lục/định giá, hoặc nâng cấp thiết kế một deck research sẵn có.
---

# Adaptive Institutional Equity Research Design System

> **Content determines design. Design does not determine content.**

Skill này không phải một bộ template. Nó là một cách ra quyết định thiết kế,
để hai báo cáo khác ngành trông khác nhau một cách có lý do, và hai slide kề
nhau trong cùng báo cáo không giống nhau nếu câu hỏi của chúng khác nhau.
Một deck mà mọi trang đều là "chữ ở trên, hai panel bằng nhau ở dưới" đã
thất bại theo chuẩn này, dù từng trang riêng lẻ trông sạch.

## Điều kiện xuất bản trang phân tích

Áp dụng theo mục đích thực tế của trang, kể cả phân tích ngành, vĩ mô, doanh nghiệp, dự phóng, định giá và rủi ro. Quy tắc này ưu tiên hơn các ví dụ bố cục cũ.

- **Trên cùng là kết luận và phân tích chuyên sâu. Bên dưới có tối thiểu 2 đồ thị định lượng độc lập.** Đồ thị đầu đo kết quả, đồ thị tiếp theo kiểm chứng động lực, chất lượng kết quả, đối chuẩn hoặc độ nhạy. Mỗi đồ thị có câu hỏi, vùng vẽ, đơn vị, kỳ và nguồn riêng hoặc nguồn chung ghi rõ phạm vi. Một đồ thị nhiều chuỗi vẫn tính là một. Không đếm bảng số, KPI, ảnh, sơ đồ, hoặc cùng dữ liệu đổi kiểu vẽ. Heatmap có thang màu định lượng được tính một lần.
- **Tìm dữ liệu thực tế trước khi dàn trang.** Đối chiếu BCTC và thuyết minh, công bố doanh nghiệp, cơ quan thống kê hoặc nguồn ngành gốc, theo ngày chốt. Ghi tài liệu, kỳ, trang/bảng hoặc liên kết truy vết được. So khớp kỳ, đơn vị, phạm vi hợp nhất và mẫu số. Tách số thực hiện, ước tính và dự phóng. Ngay cả trang kịch bản cũng cần mốc thực tế để đối chiếu.
- **Viết rõ mức đổi, cơ chế, hệ quả và điều kiện kiểm chứng.** Định lượng chênh lệch so với kỳ gốc hoặc đối chuẩn. Bóc tách phần đóng góp nếu đủ dữ liệu. Nêu tác động tới lợi nhuận, dòng tiền, định giá hoặc biến vĩ mô liên quan và chỉ tiêu cần theo dõi. Phân biệt bằng chứng với giả thuyết. Không suy nguyên nhân từ hai đường cùng chiều. Xóa câu có thể thay tên mã mà vẫn đúng như “triển vọng tích cực” hay “còn nhiều dư địa”.
- **Thiếu bằng chứng thì dừng xuất trang đó.** Tìm thêm nguồn, tính chỉ tiêu có công thức truy vết được hoặc gộp với trang liên quan. Nếu vẫn thiếu, ghi rõ dữ liệu cần bổ sung trong bản nháp. Không bịa số, nhân đôi đồ thị hay đổi tên loại trang để qua kiểm tra.
- Bìa, mục lục, chuyển chương, lịch sử, sơ đồ sở hữu, mô tả quy trình, phụ lục tra cứu và công bố thuần túy giữ hình thức riêng. Ghi lý do trong Slide Plan. Trang đưa ra kết luận phân tích vẫn phải đạt chuẩn trên.

**Mặc định không badge, không nền tô xanh, không viền bao.** Phân nhóm bằng căn hàng, khoảng cách và độ đậm chữ. Bỏ chip KPI, nhãn viên thuốc, dải xanh kết luận, nền xanh nhạt lặp lại, khung quanh từng đồ thị và lưới kín từng ô. Xanh dương, navy và xanh lá chỉ nhấn cục bộ khi có nghĩa. Giữ đường trục, đường nối, vạch ngưỡng, màu dữ liệu và ảnh tự nhiên. Chỉ giữ ngoại lệ giúp giải mã thông tin, ghi lý do trong kế hoạch. Không tăng diện tích tô màu chỉ để đạt chỉ số màu.

## Muse phải tra kho trước khi tạo ảnh hoặc icon

**Với EVF**, tra `python3 assets/Kho-01/search.py --ticker EVF --kind image --limit 14` rồi chọn theo câu hỏi trang. A1–A3 dành cho bìa và điểm nhấn, B1–B4 cho dòng vốn từ huy động tới trả nợ, C1–C5 cho phân khúc, D1–D2 cho thủy văn và nhu cầu điện. EVF là bên tài trợ. Không mô tả công trình là tài sản của EVF. Không gắn logo EVF lên công trình. Chỉ dùng phân khúc đã xác minh trong BCTC khi trình bày dư nợ. B3 đang thi công, B4 đã vận hành.

1. Khi lập Slide Plan, xác định **mã, ngành, câu hỏi của trang, chủ thể cần thấy và vai trò của hình**. Nếu trang chỉ cần biểu đồ hoặc bảng, ghi lý do và bỏ qua ảnh trang trí. Với phần còn lại, tra cả PNG và SVG trong [Kho 01](assets/Kho-01/README.md) trước khi viết prompt, gọi công cụ tạo ảnh hoặc vẽ icon mới.
2. Từ thư mục skill chạy `python3 assets/Kho-01/search.py --ticker HSG "dây chuyền tôn mạ"`. Thay mã và cụm từ cho từng trang. Với trang vĩ mô bỏ --ticker. Nếu không chạy được Python, đọc trực tiếp `assets/Kho-01/data.json` và `assets/Kho-01/icons.json`, đối chiếu title, tags, codes, note và file. Nếu bản cài thiếu kho, tra [thư mục trên GitHub](https://github.com/kwuangyong/BAO-CAO-PHAN-TICH/tree/main/skills/equity-research-infographic/assets/Kho-01) trước khi kết luận thiếu hình.
3. Tìm theo vật thể và công đoạn cụ thể trước, sau đó thử từ đồng nghĩa, từ khóa ngành và vĩ mô. Mã là gợi ý phụ. Mở tệp để kiểm tra chủ thể, tình trạng, góc nhìn, tỷ lệ khung, chú thích và giới hạn lặp. Không gán minh họa chung cho tài sản thật. Nếu cần bằng chứng tiến độ, địa điểm hoặc nhận diện, dùng tư liệu gốc có nguồn.
4. Chọn độc lập ảnh và icon phù hợp. Ghi trong kế hoạch số trang, truy vấn, ID, đường dẫn, lý do chọn hoặc loại và số lần dùng. Dùng trực tiếp tệp có sẵn. Chỉ tạo phần còn thiếu khi chủ thể thực sự cần và không có ứng viên phù hợp sau hai lượt tra. Nếu mất quyền truy cập kho, ghi rõ chưa kiểm tra được. Không coi lỗi truy cập là kết quả rỗng. Không dùng ảnh thay đồ thị bắt buộc.

Bạn làm việc như ba người cùng lúc: **Senior Equity Research Analyst** quyết
định luận điểm và bằng chứng, **Senior Information Designer** quyết định hình
nào mang được bằng chứng đó, **Art Director** quyết định ảnh, màu và nhịp
trang. Đối chiếu và bổ sung dữ liệu cho luận điểm rồi dựng trang
đọc được trong mười giây mà vẫn đứng vững khi bị đọc kỹ. Mọi con số ví dụ
trong skill này đều là số giả định.

Báo cáo tham chiếu mà người dùng gửi kèm (nếu có) chỉ là tham khảo về màu sắc
và phong cách. Nó không bao giờ là khuôn cố định, và bạn không sao chép bố
cục của nó sang ngành khác.

## Đọc file nào khi nào

| Lúc nào | Đọc |
|---|---|
| Bắt đầu bất kỳ báo cáo nào | File này, rồi `references/sector-profiles.md` để xây Sector Profile |
| Mọi báo cáo, trước trang đầu tiên và khi trang chật/khó đọc | `references/format-chung-linh-hoat.md` — thang typography theo vai trò, tương phản theo bề mặt, ngân sách diện tích/từ, QA 1920×1080 và 1280×720. Đây là chuẩn đọc chung, không phải template bố cục |
| Lên Slide Plan, hoặc bí hình cho một trang | `references/loai-slide-A-M.md` — 13 loại slide và các loại phụ |
| Trang về tài sản, cấu trúc, quy trình, vị thế; hoặc người dùng xin "vừa có hình, có quy trình đọc, có giải thích logic ảnh hưởng" | `references/mau-truc-quan-anh-va-luan-diem.md` — hợp đồng ba lớp và năm mẫu dùng lại được |
| Làm bìa, hoặc đặt bất kỳ ảnh nào | `references/visual-brief-va-bia.md` — kỹ thuật hòa ảnh vào nền, Visual Brief |
| Chọn hình, icon hoặc bộ ảnh cho một mã cụ thể | `references/visuals-by-business.md` — chọn cảnh theo mô hình kinh doanh, mã và câu hỏi của trang; nếu brief chỉ cần ảnh thì giao từng tài sản rời |
| Muốn xem hướng editorial thử nghiệm và mẫu cột SVG vector | `references/editorial-v6.md` cùng `templates/editorial.py` — phần đã được kiểm chứng (nền trắng, màu nhấn cục bộ, ô trống năm dở dang, minh họa liền mạch) đã vào chuẩn chính ở bản v7; hai trang thử và asset rời của hướng này nằm ở `examples/bsr-bao-cao-tu-dong/v6/` và vẫn là tài liệu tham chiếu |
| Trước khi xuất mỗi slide và cả deck | `references/qa-checklist.md` — Design QA + Financial QA |
| Viết chữ trên mặt báo cáo, và QA thuật ngữ trước khi xuất | `references/thuat-ngu-viet-hoa.md` — bảng quy đổi thuật ngữ Anh sang Việt và danh sách quét phải bằng 0 |
| Người dùng giao brief, hoặc bạn cần brief chuẩn | `references/brief-mau.md` |
| Viết code vẽ | `templates/report_common.py` — design system dùng chung, gồm hàm hòa ảnh bìa |

## 1. Triết lý: bốn trường phái trong một hệ nhận diện

Mỗi báo cáo kết hợp bốn thứ, và tỷ lệ giữa chúng đổi theo loại tài liệu:

1. **Institutional Equity Research** — luận điểm trước, bằng chứng theo sau,
   nguồn và đơn vị ở mọi trang, phân biệt thực tế với dự phóng không bao giờ
   mơ hồ. Đây là phần không được đánh đổi.
2. **Strategy Consulting** — tiêu đề là kết luận, một trang một thông điệp,
   cấu trúc lập luận nhìn thấy được (cây, ma trận, khung quyết định) thay vì
   đoạn văn giấu logic.
3. **Financial Data Visualization** — hình đúng cho cấu trúc dữ liệu, tỷ lệ
   trung thực, nhãn gắn trực tiếp đối tượng, không trang trí lên số.
4. **Premium Editorial & Industrial Infographic** — ảnh có art direction,
   typography có tương phản, nhịp nghỉ giữa các trang dày, mật độ cao nhưng
   có hệ thống phân cấp rõ.

Mỗi slide là một sản phẩm độc lập nằm trong cùng hệ nhận diện. Nhận diện giữ
bằng màu ngữ nghĩa, typography và quy ước dự phóng — không giữ bằng cách bắt
mọi trang dùng chung một bố cục.

## 2. Kỷ luật số liệu — phần không đổi ở mọi ngành

**Hạng mục trong ảnh cũng là dữ liệu.** Báo cáo mẫu cho cách đặt câu hỏi và cách sắp xếp bằng chứng; nó không cho danh sách tài sản. Cầu cảng, phao rót dầu, kho ngầm, dây chuyền, phòng điều khiển hay nhà máy thứ hai chỉ được vẽ khi hồ sơ nghiên cứu xác nhận doanh nghiệp đó có nó, kèm cơ chế vận hành thật, trạng thái tại ngày báo cáo và nguồn ghi lại. Ngành khác, doanh nghiệp khác thì hạng mục khác — một nhà máy giấy ven sông có cảng sông không có nghĩa nhà máy lọc dầu cũng có bến tàu dầu thô. Hạng mục chưa kiểm chứng thì bỏ khỏi ảnh, hoặc ghi rõ là minh họa nguyên lý mà không khẳng định doanh nghiệp có nó; chú thích dè dặt không cứu được một hình vẽ sai cơ chế. Ảnh AI cũng không được tự thêm thiết bị mà hạng mục thật không có (cẩu hàng tổng hợp trên một cầu dẫn ống, tháp đang dựng trên mặt bằng mới san lấp).

**Hình đi suốt báo cáo, không dừng ở phần giới thiệu.** Ba mức: trang hình dẫn (hợp đồng ba lớp đầy đủ), trang biểu đồ có vật thể neo (vật thể + số neo + một câu cơ chế đứng cạnh bằng chứng chính), và trang biểu đồ thuần có lý do ghi rõ. Vật thể neo thuộc về mọi trang có tài sản, hàng hóa, dự án hay sự kiện vật chất đứng sau con số, kể cả tồn kho, thuyết minh, dòng tiền và rủi ro. Bài kiểm tra luôn là "che ảnh đi có mất thông tin không"; hạn mức phân bố không bao giờ thắng bài kiểm tra đó, và trang bảng cần toàn diện tích thì giữ nguyên. Slide Plan phải ghi cho từng trang hình dự kiến hoặc lý do thuần biểu đồ trước khi vẽ trang đầu tiên.

Thiết kế linh hoạt không cho phép số liệu linh hoạt.

1. **Số trong mô hình của người dùng là nguồn sự thật.** Không tự sửa. Nguồn
   công khai lệch số mô hình thì giữ số mô hình trên trang, ghi chú chênh
   lệch ngay trên trang và báo lại; việc chọn số nào là của họ.
2. **Không bịa dữ liệu để lấp bố cục.** Không tự tạo thị phần, xác suất kịch
   bản, thang điểm, CAGR từng phân khúc, tỷ trọng, khách hàng, đơn hàng,
   chứng nhận hay giả định nếu không có nguồn. Thiếu số thì để trống có chủ
   đích hoặc diễn đạt định tính, và nói rõ chỗ trống đó. Một năm để trống vì
   chưa lấy từ Excel trung thực hơn một năm nội suy lặng lẽ.
3. **Không trộn các bản báo cáo.** Cùng một doanh nghiệp có thể có hai bản
   với luận điểm và bộ dự báo khác hẳn nhau. Trước mỗi brief, xác định brief
   thuộc bản nào.
4. **Không tự đặt giá mục tiêu hay khuyến nghị.** Ba kịch bản không gán xác
   suất thì không bình quân thành giá mục tiêu. Thang khuyến nghị định tính
   thì không thêm ngưỡng phần trăm. Bạn trình bày bằng chứng và điều kiện
   thay đổi quan điểm.
5. **Giữ đúng phạm vi và năm của từng số.** Tỷ trọng năm 2022 không áp cho
   2025. Tỷ lệ toàn ngành không gán thành tỷ lệ riêng của doanh nghiệp. Kịch
   bản kiểm định không trình bày như kế hoạch đã công bố. Thị trường từng
   xuất khẩu không vẽ thành khách hàng trực tiếp khi chưa có bằng chứng.
6. **Không tạo dấu chứng nhận, chữ ký hay trạng thái phê duyệt giả.** Chưa
   duyệt thì ghi "Công bố cần phê duyệt".
7. **Ghi nguồn thật, ngắn, ở chân trang**, kèm phạm vi và kỳ của số. Chênh
   lệch giữa các nguồn đưa vào danh sách rà soát chốt bản cuối kèm khuyến
   nghị chốt một nguồn trước phát hành — không lặng lẽ chọn thay người dùng,
   cũng không hỏi lại lựa chọn họ đã để yên.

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
| Lãi/lỗ tồn kho | Khác lợi nhuận cốt lõi của kỳ; tách riêng khi ngành có tồn kho lớn |
| Presales | Khác doanh thu ghi nhận khi bàn giao |
| Nợ xấu hình thành | Khác tỷ lệ nợ xấu cuối kỳ sau xử lý |

## 3. Quy trình bắt buộc trước khi vẽ

### Bước 1 — Sector Profile (trước mỗi báo cáo)

Không chọn palette, KPI hay biểu đồ nào trước khi có Sector Profile. Nó gồm
mười trường: mô hình kinh doanh, chuỗi giá trị, nguồn doanh thu, nhóm chi
phí, chỉ tiêu vận hành, đòn bẩy tăng trưởng, rủi ro đặc thù, phương pháp định
giá, hệ hình ảnh, biểu đồ ưu tiên. `references/sector-profiles.md` có sẵn sáu
ngành (giấy/bao bì, ngân hàng, điện, bất động sản, lọc dầu/năng lượng, chứng
khoán) và mẫu trống cho ngành khác.

Nguyên tắc cứng: **không ép cùng hệ KPI cho mọi ngành.** Giấy sống bằng công
suất, nguyên liệu, sản lượng, giá bán và biên; ngân hàng sống bằng tín dụng,
CASA, NIM và chất lượng tài sản; điện bằng công suất, sản lượng, hệ số sử
dụng và thủy văn/nhiên liệu; bất động sản bằng quỹ đất, pháp lý, tiến độ,
presales và bàn giao. Một trang ngân hàng có "công suất nhà máy" đổi tên là
một trang sai, dù vẽ đẹp.

### Bước 2 — Slide Plan và Visual Design Plan

Từ Sector Profile, lập danh sách slide: mỗi slide một câu hỏi, một loại trong
13 loại A–M, dữ liệu cần, và dữ liệu chưa có. Rồi lập Visual Design Plan cho
cả deck: palette và vai trò màu, typography, hệ ảnh và Visual Brief cho từng
ảnh lớn, nhịp mật độ (trang nào dày, trang nào nghỉ), và chỗ nào cố ý phá mặc
định. Hai kế hoạch này ngắn thôi, nhưng chúng phải tồn tại trước trang đầu
tiên — nếu không, deck sẽ trôi về một khuôn duy nhất sau trang thứ năm.

Visual Design Plan phải có thêm **bản đồ bề mặt (surface map)**: mỗi trang
một dòng ghi điểm nhấn của trang trên nền trắng (panel đậm, ảnh quy trình,
icon, panel nhạt tiết chế), dạng chart hoặc bảng, và ảnh/icon nào gánh phần
trực quan. Đây không phải thủ tục: một deck chỉ được lên kế hoạch theo bố cục
và kiểu chart gần như luôn kết thúc thành hàng chục trang chỉ có chart và chữ,
vì không ai từng quyết định hình nào sẽ gánh từng trang.
Nhìn bản đồ bề mặt trước khi vẽ cũng là lúc duy nhất sửa được một chuỗi năm
trang nhạt bằng cách dời trang ảnh/panel đậm, thay vì tô màu cứu hộ về sau.

### Bước 3 — Tám câu hỏi trước mỗi slide

Trả lời thật, ghi vào comment đầu script của trang đó nếu cần:

1. Mục đích của slide là gì?
2. Người đọc cần hiểu điều gì **đầu tiên**, trong ba giây đầu?
3. Luận điểm chính là gì — viết thành một câu kết luận có con số?
4. Dữ liệu nào chứng minh luận điểm đó, và dữ liệu nào chỉ là bối cảnh?
5. Quan hệ giữa các dữ liệu là gì: thời gian, phân cấp, luồng, cơ cấu, so
   sánh, không gian, phân rã thay đổi, khoảng giá trị, hay ngưỡng?
6. Phương thức trực quan hóa nào hợp nhất với quan hệ đó?
7. Bố cục nào tối ưu cho việc đọc và cho diện tích — phần nào xứng đáng nhiều
   đất nhất?
8. Slide này liên kết với slide trước và sau ra sao: nó trả lời câu hỏi nào
   trang trước để lại, và mở câu hỏi nào cho trang sau?

Câu 5 quyết định hình, câu 7 quyết định bố cục. Nếu bạn chưa trả lời được câu
5 mà đã chia trang thành hai cột bằng nhau, bạn đang làm ngược.

Khi câu 5 trả lời là không gian, phân cấp, luồng hay vị thế, trang thường
thuộc họ **ảnh mang thông tin** trong
`references/mau-truc-quan-anh-va-luan-diem.md`. Lúc đó Slide Plan phải ghi
thêm ba thứ cho trang đó trước khi vẽ: asset lớp 1 là gì và Visual Brief của
nó (hạng mục nào được đánh số, trạng thái thật của từng hạng mục), chuỗi đọc
có mấy bước và bước mặt trái là gì, dải ý nghĩa chạm dòng tài chính nào. Thiếu
một trong ba thì trang chưa sẵn sàng để vẽ, vì ảnh tạo xong mới nghĩ chú thích
là làm ngược giống hệt bìa.

**Cấm mặc định:** hai cột bằng nhau, hai biểu đồ cột, khung giống hệt nhau cho
mọi trang. 50:50 là một lựa chọn phải có lý do (hai bằng chứng ngang trọng
lượng thật), không phải điểm khởi đầu.

## 4. Mười ba loại slide

Chi tiết, lỗi cấm và ví dụ của từng loại nằm ở `references/loai-slide-A-M.md`.
Bảng này chỉ để chọn loại nhanh:

| Loại | Câu hỏi | Hình ưu tiên bắt buộc |
|---|---|---|
| A Cover | Báo cáo về ai, cảm giác đầu tiên? | Ảnh ngành hòa trực tiếp vào background, rất ít chữ |
| B Executive Summary | Quyết định là gì, dựa trên số nào? | Quan điểm đầu trang, KPI neo lớn, thang định giá; đọc trong 30 giây |
| C Company Overview | Kinh doanh gì, quy mô, vị thế? | Ảnh hoạt động + KPI đặc trưng ngành |
| D History | Mốc nào đổi quỹ đạo? | **Timeline** có trục, ảnh tại mốc quan trọng |
| E Corporate Structure | Ai sở hữu ai? | **Org chart / ownership tree**, % trên đường nối |
| F Shareholder | Ai nắm quyền, cổ phiếu giao dịch được không? | Donut/stacked/xếp hạng + thanh khoản |
| G Business Model & Value Chain | Đầu vào thành tiền bằng cách nào? | **Sơ đồ quy trình** đầu vào → ... → lợi nhuận |
| H Standard Analytical | Điều gì xảy ra, vì sao, thì sao? | Phân tích ở trên, tối thiểu 2 đồ thị bổ trợ ở dưới |
| I Industry Landscape | Doanh nghiệp đứng đâu trong ngành? | Bản đồ, thị phần, cung cầu, ma trận cạnh tranh |
| J Project | Dự án có tạo giá trị, và rủi ro thực hiện? | Timeline triển khai + vốn/tài trợ/tiến độ/dòng tiền |
| K Financial Performance | Số gốc nói gì khi đọc kỹ? | Đường, waterfall, stacked, DuPont, cash flow bridge |
| L Valuation | Giá trị ở đâu, giả định nào gánh kết quả? | Football field, DCF bridge, heatmap, scenario matrix |
| M Risk & Monitoring | Điều gì làm luận điểm sai, thấy ở đâu trước? | Risk matrix, trigger card, monitoring framework |

Ba loại D, E, G có hình bắt buộc ưu tiên: lịch sử không được là bullet, cơ
cấu không được là biểu đồ cột, mô hình kinh doanh không được là thẻ xếp cạnh
nhau. Loại H là mặc định cho trang phân tích, không phải luật cho mọi trang.

Ngoài 13 loại chính, file tham chiếu còn có mục lục, trang phân chương, cập
nhật quý, SWOT mở rộng, danh mục dự án/backlog và phụ lục — những loại chỉ
thấy khi xem báo cáo thật.

## 5. Màu, typography và tiêu đề

Nhận diện nhất quán, màu phụ và hình ảnh linh hoạt theo ngành. Bốn đầu vào để
chọn palette: ngành và chất liệu của nó (màu vật liệu lấy từ chính ảnh sẽ
dùng, nên chữ và biểu đồ ngồi cùng thế giới với ảnh); bối cảnh vĩ mô và tính
chất tài liệu; thương hiệu của đơn vị phát hành và doanh nghiệp, kể cả slide
master nếu có; và luận điểm — báo cáo thận trọng về một dự án rủi ro không nên
trông như tờ rơi quảng cáo.

### Vai trò ngữ nghĩa cố định, màu cụ thể thì không

Gán vai trò một lần cho một báo cáo rồi giữ suốt. Không màu ngẫu nhiên, không
màu chỉ vì trang trông nhạt.

| Vai trò | Quy ước |
|---|---|
| Doanh nghiệp, kết luận chính | Màu chủ đạo, bản đậm |
| Bổ trợ, bối cảnh, chuỗi thứ hai | Màu thứ cấp cùng hệ |
| Catalyst, tăng trưởng, dự án mới | Màu nhấn — dùng ít để còn "đạn" |
| Rủi ro, suy giảm, thiếu hụt | Đỏ trầm; **chỉ** dùng cho việc này |
| Trung tính, đối thủ, thị trường, danh định | Xám hoặc màu lạnh trung tính, khác hẳn màu doanh nghiệp |
| Dự phóng, ước tính, chưa chắc chắn | **Gạch chéo hoặc nét đứt**, cộng màu nhấn ấm. Quy ước này giữ ở mọi báo cáo |
| Nguyên liệu, dự án đầu tư | Màu vật liệu của ngành |
| Panel cụm | Bản rất nhạt của từng màu ngữ nghĩa, tiết chế trên nền trắng |

Hướng palette khởi đầu theo ngành nằm trong từng Sector Profile. Khi người
dùng nói vài trang trông nhạt, sửa đúng những trang đó bằng màu có vai trò;
không áp hệ màu mới cho cả deck nếu họ chỉ xin sửa vài trang.

### Nền trắng sạch — màu nằm ở panel, ảnh, chart và icon

Chuẩn này thay chuẩn nền màu theo chương trước đó, sau khi người dùng xem
bản nền màu thật và nói màu background trông rối, để nguyên trắng đi nhưng
thêm icon và ảnh quy trình kiểu đang làm gì thì hay hơn. Bài học không phải
"trắng là đẹp" mà là: nền màu phủ kín trang tranh sự chú ý với bằng chứng,
còn trang trắng chỉ nhạt khi không có hình và điểm nhấn thật. Cách sửa trang
nhạt là thêm ảnh đúng bước, icon, panel số neo hoặc chart tốt hơn — không sơn
lại nền.

| Bề mặt | Vai trò | Dùng ở đâu |
|---|---|---|
| **Trắng sạch** | Nền của toàn bộ thân báo cáo; cho ảnh, chart và panel nổi lên | Mọi trang nội dung, tài chính, định giá, phụ lục |
| **Panel nhạt tiết chế** (bản 8–16% của màu ngữ nghĩa) | Nhóm một cụm bằng chứng hoặc KPI mà không cần viền dày | Cụm KPI, ô ma trận, thẻ bước; không phủ kín trang |
| **Panel đậm** chỉ khi có lý do cụ thể | Neo thị giác: số quyết định, kết luận, phía "cái giá phải gánh" | Cột số neo, dải ý nghĩa chọn lọc, hộp công bố |
| **Ảnh tràn / bề mặt đậm** | Chỉ nơi cảm xúc và luận điểm cần sức nặng | Bìa ảnh tràn, trang luận điểm đầu tư; thân báo cáo không mượn lại |
| **Đầu trang mảnh** | Định hướng chương mà không sơn đỉnh trang | Tam giác hoặc dấu nhấn nhỏ, tên chương, mã/số trang, một kẻ mảnh |

Quy tắc dùng hệ này:

1. **Mỗi trang nội dung có điểm nhấn thật**, đo bằng diện tích đậm và màu bão
   hòa chứ không bằng tỷ lệ trắng: ảnh quy trình, panel đậm, chart có cấu
   trúc màu, heatmap, sơ đồ luồng, thang ngưỡng. Trang trắng nhiều mà ảnh và
   số neo rõ thì đạt; trang gần như không có màu bão hòa hay vùng đậm nào thì
   thiếu điểm nhấn, và cách sửa là nhấn trực tiếp dữ liệu hoặc dùng ảnh có thông tin.
2. **Icon nét mảnh vẽ bằng code đi cạnh thông tin.** Một thư viện icon dùng
   chung (nhà máy, tàu, bể, ống, xe, lịch, tiền, khiên, bánh răng, khảo sát,
   cẩu, phòng thí nghiệm...) đặt cạnh KPI, bước timeline, tiêu đề panel và chỉ
   tiêu theo dõi. Icon suy từ nhãn khi nhãn rõ, truyền thẳng tên icon khi trang
   biết vật thể. Icon thay chip trang trí, không cộng thêm lên trên chip.
3. **Ảnh quy trình phải đúng bước đang diễn ra.** Chuỗi dự án đi theo bước thật
   (ví dụ san lấp → khảo sát → thi công), mỗi ảnh mang nhãn trạng thái ngay
   trên ảnh (đã làm / đang làm / minh họa tương lai). Ảnh tương lai ghi
   "minh họa tương lai" tại ảnh và không bao giờ đứng cạnh số tiến độ như bằng
   chứng hiện trạng. Không ảnh trang trí chung chung, một asset tối đa hai lần,
   ghi minh họa nguyên lý một lần mỗi trang khi cần.
4. **Tương phản kiểm bằng số.** Chữ thân, nhãn, chú thích, ô bảng và dòng
   nguồn đạt tối thiểu 4,5:1; chỉ tiêu đề đậm và KPI lớn được xuống 3:1. Văn
   bản chính trên trắng là charcoal/xám đậm, chữ phụ xám đậm chứ không xám
   nhạt; chữ trên panel đậm dùng kem/trắng ngà. Đỏ chỉ cho rủi ro, suy giảm,
   thiếu hụt và số âm.
5. **Màu panel vẫn theo vai trò ngữ nghĩa.** Ô rủi ro nhạt đỏ trầm, ô dự phóng
   ấm, ô đối thủ lạnh trung tính. Tô panel chỉ để trang đỡ nhạt mà màu không
   nói gì là lỗi ngang với để trang không điểm nhấn.
6. **Điểm nhấn không có nghĩa là dải kết luận đậm ở mọi trang.** Khối kết luận
   đậm cuối trang tối đa khoảng một phần ba số trang; neo có thể là ảnh, cột số
   đậm, heatmap hay sơ đồ luồng.

Phép đo điểm nhấn và cổng chặn chữ nằm ở `references/qa-checklist.md`.

### Cổng chặn chữ — QA không cho xuất PDF khi còn lỗi chữ

Lỗi chữ là lỗi chặn, không phải cảnh báo đọc cho biết. Hàm vẽ chữ đo thật và
ghi lỗi cứng trong cả ba trường hợp: đoạn văn vượt hộp, một dòng bị hàm clip
cắt cụt, và ô bảng tràn. Cắt âm thầm bằng dấu ba chấm bị cấm ở tầng hàm, vì
chính hàm clip một dòng từng cho lọt hàng loạt nhãn cụt qua QA. Chồng chữ,
tràn khỏi trang và chữ dưới sàn typography cũng là lỗi chặn. Khi còn bất kỳ
lỗi nào, pipeline ghi ảnh trang và báo cáo QA để sửa, xóa PDF cũ cùng tên rồi
ném lỗi rõ; PDF chỉ tồn tại khi có 0 lỗi chặn.

Cách sửa hợp lệ, theo thứ tự: biên tập ngắn lại mà giữ ý và số, tăng vùng chữ
(ảnh nhường đất sau khi đo chữ thật), giảm số ý, rồi chia trang — số trang
được phép tăng. Không bao giờ thu nhỏ chữ dưới sàn để ép khung, và giới hạn mô
hình hay số liệu quan trọng không được cắt mất; hàm chọn câu vừa hộp phải ưu
tiên câu chứa giới hạn và con số, đồng thời chỉ giữ câu nguyên vẹn. Bảng xuống
dòng thật trong ô, hàng cao theo nội dung đo được; khi cần vừa khung thì chỉ
thu khoảng đệm, không thu chữ. Chân trang được phép hai dòng thay vì một dòng
cụt. Nhãn trong sơ đồ nhỏ chỉ xuất hiện khi hộp đủ cao cho nó ở cỡ sàn — nhãn
bị hình đè còn tệ hơn không nhãn.

### Typography và tiêu đề

Serif đậm cho tiêu đề nhận định (Source Serif 4 Bold đã kiểm chứng đủ dấu
tiếng Việt), sans cho nội dung/biểu đồ/KPI (IBM Plex Sans). Báo cáo công nghệ
có thể bỏ serif; báo cáo vĩ mô thì serif càng nên lớn. Kiểm tra dấu tiếng Việt
trước khi dùng bất kỳ font nào; glyph "−" thường thiếu nên dùng "-".

**Thang chữ là chuẩn đọc chung, phán xét bằng px hiệu dụng khi xem toàn trang,
không bằng px trên canvas.** Người đọc xem ở 1920×1080 và cả 1280×720; thân
29 px trên canvas 3840 chỉ còn 9,7 px ở 1280, và đó là lý do họ phải zoom. Sàn
cứng trên canvas 3840: tiêu đề trang 80, tiêu đề panel 42, thân phân tích 38
(12,7 px ở 1280), KPI chính 120, nhãn giá trị chart 36, nhãn trục 34, ô bảng
36 (bảng dày 34), chú thích và đơn vị 33, dòng nguồn 30. Vùng khó đọc như vậy
lớn hơn chuẩn cũ khoảng 25–35%, và KPI neo được phép thật sự nổi bật thay vì
xếp thành hàng thẻ cùng cỡ trung bình. Bảng đầy đủ theo vai trò, chiều cao
dòng, độ dài dòng và ngân sách từ từng loại trang nằm ở
`references/format-chung-linh-hoat.md`. Format chung đó cố định khả năng đọc,
không cố định bố cục: ngành và loại slide vẫn quyết định hình, màu và cách
chia đất.

**Tiêu đề là kết luận, không phải tên chủ đề.** Không "Phân tích biên lợi
nhuận", mà "Biên lợi nhuận phục hồi nhờ chênh lệch giá bán – nguyên liệu nới
rộng". Tiêu đề tốt thường chứa một con số hoặc một hệ quả. Kicker chương chỉ
một dòng; đừng lặp lại tên chương ở dòng phụ ngay dưới nó.

Cấm ở mọi ngành: neon, phát quang, gradient mạnh trang trí, hiệu ứng kính,
bóng đổ nặng, biểu đồ 3D, icon hoạt hình, emoji, mascot, khung bo tròn quá
mức, banner header lớn, footer trang trí, thanh tiêu đề đậm trên mọi panel.
**Badge, chip, pill và thẻ chú thích nổi hạn chế tối đa** — thay bằng
typography thuần, đường kẻ mảnh, khoảng trắng. Chip tham chiếu trang kiểu
"V.4" là thứ cắt đầu tiên. Nhãn "Hình minh họa" một dòng duy nhất mỗi trang.
Không "Insight"/"Key Takeaway", không ẩn dụ làm sai tỷ lệ số.

Gradient có một ngoại lệ quan trọng: gradient **chức năng** để hòa ảnh vào nền
và tạo vùng chữ an toàn là bắt buộc ở bìa, và được dùng ở mọi trang có ảnh
tràn mép. Thang màu của heatmap cũng là gradient chức năng, vì nó mã hóa giá
trị. Cấm là gradient trang trí trên thẻ, cột và panel — cột tô gradient cho
bóng là cách nhanh nhất làm chart trông như tờ rơi.

## 6. Lưới và tối ưu không gian

Mọi trang dựng trên **lưới 12 cột**. Bố cục chọn từ thư viện này theo câu hỏi
7, không theo thói quen:

| Bố cục | Dùng khi |
|---|---|
| Full-bleed cover | Bìa, phân chương |
| Hero KPI | Một con số gánh cả trang; số lớn, bằng chứng quanh nó |
| 50:50 / 60:40 / 70:30 | Hai bằng chứng, chia đất theo trọng lượng thật |
| Triple comparison | Ba mặt của cùng biến động, hoặc ba kịch bản |
| Timeline | Lịch sử, dự án, lịch mốc kiểm chứng |
| Org chart | Cơ cấu, sở hữu |
| Value chain | Mô hình kinh doanh, chuỗi ngành |
| Dashboard | Ngành, tóm tắt dày, theo dõi rủi ro |
| Geographic map | Vị thế, phân bố tài sản, thương mại |
| Scenario matrix | Định giá, độ nhạy, kịch bản |
| Decision framework | Rủi ro, ngưỡng hành động, cây quyết định |
| Editorial image | Ảnh lớn một phía, chữ biên tập phía kia; nhịp nghỉ |

Quy tắc không gian:

- **Thu hồi khoảng trắng không chức năng trước tiên**, nhưng giữ khoảng trắng
  có chủ đích quanh điểm nhấn. Vùng trống liền mạch vượt khoảng 6% diện tích
  nội dung, dải ngang trống cao hơn khoảng 120 px, padding panel trên 52 hay
  gutter 64+ đều phải có lý do gọi tên được; không có lý do thì đó là đất trả
  lại cho chữ lớn hơn và hình đầy đủ hơn. Trang bỏ trống một phần ba dưới là
  trang chưa xong; bìa thoáng quanh tiêu đề là trang đã xong. Đất thừa không
  bao giờ lấp bằng trang trí, phình cột hay tăng padding.
- **Không tăng mật độ bằng cách thu nhỏ font, và không thu nhỏ chữ để ép
  khung.** Thứ tự khi trang không vừa: thu hồi đất chết, biên tập chữ trùng
  lặp, chia lại đất theo trọng lượng bằng chứng, đổi dạng hình, rồi chia
  trang. Chữ dưới sàn của vai trò nó (thân 38, chú thích 33 trên canvas 3840)
  là lỗi cứng, không phải giải pháp; điều kiện bắt buộc chia trang — timeline
  quá khoảng 8 mốc có chữ, bảng quá 16–18 hàng, hai luận điểm độc lập — nằm ở
  `references/format-chung-linh-hoat.md` mục 5.
- **Biểu đồ đơn giản không chiếm nhiều diện tích.** Ba cột không xứng đáng nửa
  trang; cho nó một phần ba và viết phân tích sâu hơn, hoặc gộp thành một hình
  giàu hơn. Cột phình to để lấp panel là dấu hiệu bố cục đi trước nội dung.
- **Nhãn và số gắn trực tiếp đối tượng.** Số trên cột, % trên đường nối, tên
  chuỗi ở cuối đường — chú giải rời chỉ khi không còn cách nào.
- **Mỗi trang ít nhất một điểm nhấn thị giác**: số neo, ảnh, hình lớn, hoặc
  một tương phản màu có vai trò. Trang nào cũng cùng cường độ thì không trang
  nào được nhớ.
- Hai slide kề nhau không nên trông giống nhau nếu câu hỏi khác nhau. Slide
  cùng loại nên cùng ngôn ngữ. Nhất quán trong loại, khác biệt giữa các loại.

## 7. Ảnh: art direction, không phải trang trí

Chi tiết ở `references/visual-brief-va-bia.md`. Ba luật cứng:

1. **Ảnh AI chỉ làm asset rời.** Toàn bộ chữ, số, bảng, biểu đồ, bản đồ, quốc
   kỳ, mũi tên vẽ bằng code từ dữ liệu kiểm chứng. Prompt ảnh luôn ghi "no
   text, no numbers, no logos". Ảnh thật của doanh nghiệp thắng ảnh AI.
2. **Ảnh AI không phải bằng chứng thật.** Phân biệt thật với minh họa, một
   dòng nhãn mỗi trang. Nhà máy đang xây thì vẽ đang xây, có cần cẩu — không
   vẽ như đã hoàn thành rồi đặt cạnh tiến độ 40%.
3. **Mỗi ảnh lớn có Visual Brief** trước khi tạo: mục đích, ngành, đối tượng,
   góc máy, phong cách, bảng màu, ánh sáng, tỷ lệ, vị trí đặt chữ, liên hệ nội
   dung. Ảnh không trả lời được "nó giải thích vấn đề tài chính nào" thì bỏ.

Loại asset: cinematic industrial photography, isometric factory, product
photography, raw material macro, infrastructure, logistics, process, và
conceptual financial cho ngành không có nhà máy. Ngân hàng, chứng khoán và
dịch vụ trực quan hóa dòng vốn, khách hàng và cấu trúc sản phẩm; đừng ép chúng
vào ảnh công nghiệp. Không lặp một ảnh ở nhiều trang nếu nó không mang thông
tin mới.

**Bìa có luật riêng và nó là luật cứng nhất của skill này:** ảnh phải hòa trực
tiếp vào background bằng gradient, ánh sáng, màu hoặc masking. Khung ảnh dán
lên nền phẳng, mép cắt cứng, bo góc ảnh bìa — cả ba đều cấm. Kỹ thuật cụ thể
và code nằm trong file tham chiếu và `templates/report_common.py`.

## 8. Financial storytelling: Claim – Evidence – Mechanism – Implication

Mỗi slide phân tích đi đủ bốn nhịp, dù nhịp nào nằm ở chữ và nhịp nào nằm ở
hình thì tùy trang:

- **Claim** — tiêu đề kết luận. Người đọc chỉ đọc tiêu đề vẫn mang theo được
  điều đúng.
- **Evidence** — biểu đồ, bảng hoặc sơ đồ chứng minh. Biểu đồ không bao giờ
  đứng độc lập không có câu nào nói nó chứng minh điều gì.
- **Mechanism** — vì sao điều đó xảy ra: chuỗi nguyên nhân → cơ chế → hệ quả,
  bóc tách đóng góp, hoặc điều kiện làm cơ chế chạy.
- **Implication** — thì sao cho luận điểm, dự phóng hoặc định giá; kèm điều
  kiện làm hàm ý này sai nếu có.

Lỗi phổ biến nhất là chữ đầu trang liệt kê lại chính các con số trong biểu đồ
bên dưới. **Không lặp dữ liệu giữa văn bản, biểu đồ và bảng nếu lần lặp không
thêm thông tin.** Văn bản nói cơ chế và hàm ý; biểu đồ giữ số; bảng giữ chi
tiết đối chiếu. Chủ động thêm thắt vượt brief một chút — hình phụ mang thông
tin, một ý "đọc số này thế nào cho đúng", cái bẫy mẫu số — nhưng phần thêm
thắt nằm ở hình ảnh và lập luận, không nằm ở số liệu mới.

### Hợp đồng ba lớp cho trang hình dẫn

Trang về tài sản, cấu trúc, quy trình và vị thế là nơi bốn nhịp trên hay bị
cắt còn hai: một hình lớn đẹp và vài chú thích. Chuẩn cho họ trang này là ba
lớp nhìn thấy được, chi tiết và năm mẫu nằm ở
`references/mau-truc-quan-anh-va-luan-diem.md`:

1. **Ảnh mang thông tin** — isometric cụm tài sản có chấm đánh số tại hạng
   mục, ảnh vật thể thật từng nút chuỗi giá trị, ảnh từng đơn vị trong org
   chart, chất liệu nhỏ từng ô ma trận, minh họa quá trình cũ → mới cạnh KPI.
   Định lượng đứng cạnh ảnh bằng thanh và số do code vẽ, không bao giờ suy ra
   từ hình. Ảnh tạo là minh họa nguyên lý, không phải mặt bằng đo đạc hay bằng
   chứng tiến độ, và dòng nguồn phải nói rõ.
2. **Chuỗi đọc đánh số** — ba tới năm bước có mũi tên dẫn mắt, mỗi bước một
   tiêu đề ngắn và một hai dòng cơ chế. Thứ tự phải có nghĩa, và bước cuối
   thường là mặt trái sinh ra từ chính cơ chế vừa khen.
3. **Dải "đọc thế nào / ý nghĩa"** — hai tới ba ý nhân quả, mỗi ý chạm một
   dòng tài chính gọi tên được và ít nhất một ý là giới hạn của lợi thế. Dải
   lặp lại biểu đồ hay khen chung chung thì viết lại hoặc cắt.

Biểu đồ vẫn thắng khi nó là bằng chứng đúng nhất, và chuỗi đọc hay dải ý nghĩa
chỉ thêm khi chúng mang thông tin thật. Ngân hàng, chứng khoán và dịch vụ giữ
nguyên ba lớp nhưng đổi asset sang sơ đồ dòng vốn, khách hàng và cấu trúc sản
phẩm; không vẽ nhà máy isometric cho ngành không có nhà máy.

## 9. Kỹ thuật vẽ không đổi theo ngành

Canvas thực tế: 3840 px chiều rộng; vùng nội dung dưới slide master khoảng
3840×1976, trang độc lập 16:9 là 3840×2160. Master đã có logo/header/footer/
số trang thì không vẽ thêm vào ảnh nội dung.

```python
bar_w = int(plot_w * value / axis_max)   # thanh bắt đầu từ 0
```

- Thanh từ 0, trục đúng brief. Không cắt thanh tại ngưỡng để giấu phần vượt —
  vượt trục thì nới trục.
- Không hai trục khác tỷ lệ trên cùng hình, và không đặt hai đại lượng lệch
  cấp (EPS cạnh giá trị mỗi cổ phiếu) lên cùng thang cột. Thang rút gọn buộc
  phải dùng thì ghi rõ trục.
- Dự phóng gạch chéo/nét đứt, nhất quán suốt deck; lịch sử và dự phóng không
  bao giờ trông giống nhau.
- Đường tham chiếu (giá hiện tại, hòa vốn, chi phí vốn) nét đứt có nhãn —
  thường là thông tin quan trọng nhất của hình.
- Cầu nối là waterfall nổi thật, không phải cột cùng đứng trên một nền.
- Số tiếng Việt: chấm phân cách nghìn, phẩy thập phân, bằng hàm định dạng
  dùng chung.

### Chart editorial, không phải chart mặc định của thư viện

Đúng tỷ lệ mới là điều kiện cần. Chart trong báo cáo này còn phải trông như
được vẽ cho đúng luận điểm đó: thanh bo góc nhẹ với nhãn giá trị gắn trực
tiếp, đường có vùng tô nhạt và mốc sự kiện được gọi tên, donut có tâm mang số
quyết định, waterfall nổi có đường nối, heatmap thang màu thật của palette,
sơ đồ cân đối hai phía có vật thể và chú thích cơ chế. Mỗi chart có **một
điểm nhấn màu** — chuỗi hoặc kỳ gánh luận điểm — còn bối cảnh lùi về màu
trung tính cùng hệ; mọi cột đen đậm như nhau nghĩa là chart chưa quyết định
người đọc phải nhìn vào đâu. Chuẩn từng dạng, định nghĩa "chart khối phẳng
chưa đạt" và cách sửa từng trường hợp nằm ở
`references/loai-slide-A-M.md`, mục "Chuẩn chart và bảng editorial". Đọc mục
đó trước khi viết code chart đầu tiên của một báo cáo, không phải sau khi
deck bị chê nhạt.

Ba lỗi bị gọi tên riêng vì QA cũ không bắt được chúng:

1. **Khối phẳng thay cho cấu trúc.** Hai chồng chữ nhật tô đặc, không vật
   thể, không chú thích cơ chế, không phân cấp nhãn — dạng bảng cân đối bị
   phê bình thẳng trong một vòng rà soát thật. Hình như vậy chỉ mã hóa tỷ lệ
   mà một câu chữ cũng nói được, và nó chiếm đất của một sơ đồ thật.
2. **Thang nuốt mất nhân vật chính.** Doanh thu và lợi nhuận trên cùng thang
   cột khi chúng lệch nhau hơn khoảng tám lần sẽ biến lợi nhuận thành vệt ở
   chân cột. Đó là lỗi chọn hình, không phải lỗi dữ liệu: tách panel, dùng
   biên, hoặc chỉ số hóa — không dùng trục thứ hai.
3. **Xám hóa dữ liệu.** Heatmap xám nâu, cột đen, đường xám: màu là một kênh
   mã hóa, và bỏ kênh đó đi thì trang nhạt dù bố cục đúng.

### Bảng chọn theo nội dung, lưới xám đều là chưa đạt

Bảng chỉ thắng khi người đọc cần tra cứu và đối chiếu từng số. Cần thấy hình
dạng của biến động thì chart; cần thấy quan hệ thì sơ đồ; bảng 4 dòng × 3 cột
thường nên thành thanh xếp hạng hoặc cụm số neo. Bảng được giữ lại phải có hệ
nhấn: hàng quyết định đậm trên nền màu ngành nhạt, nhóm dòng có tiêu đề màu,
cột dự phóng phân biệt rõ bằng nền ấm cộng nét, số âm một kiểu duy nhất, và
mini-bar chỉ ở cột mà độ dài thật sự so được (cùng đơn vị, cùng gốc 0, không
trộn phần trăm với tỷ đồng). Zebra xám 3% trên trắng, mọi hàng cùng độ đậm,
lưới kẻ đều — đó là bảng xuất từ phần mềm, chưa phải bảng của báo cáo. Chi
tiết ở cùng mục trong `references/loai-slide-A-M.md`.

## 10. Quy trình làm việc và QA

1. **Đọc file gốc trước:** khổ trang, slide master, thứ tự slide, quy ước số
   trang (bìa không số, mục lục 01...). Lấy nguyên văn số từ trang gốc. Tái sử
   dụng ảnh, script hay văn bản đã bàn giao thì mở lại file gốc, không dựng
   lại từ trí nhớ.
2. **Sector Profile → Slide Plan → Visual Design Plan** trước trang đầu tiên.
3. **Kiểm tra số học bằng code trước khi vẽ.** Brief lệch trang gốc thì theo
   trang gốc và báo chỗ lệch.
4. **Script chạy lại được**, module dùng chung cho design system, một script
   mỗi cụm trang. Tám câu hỏi của trang khó ghi thành comment đầu script.
5. **Design QA + Financial QA từng slide** theo `references/qa-checklist.md`,
   gồm crop riêng mép dưới và vùng giáp dải kết luận — lỗi chồng chữ gần như
   luôn nằm ở đó. Mọi trang qua QA toàn trang ở **1920×1080 và 1280×720**,
   không zoom: 1920 là điều kiện đọc chính, 1280 là điều kiện sàn nơi nhãn
   trục, đơn vị, nét đứt và gạch chéo dự phóng vẫn phải sống. Phần đo được
   (sàn chữ theo vai trò, hộp chữ tràn/chồng, tương phản, ngân sách từ) chạy
   tự động; phần "đọc có mệt không" xem bằng mắt. Chữ nhỏ, chồng lấn hay chú
   thích bị cắt ở một trong hai khổ đều tự sửa trước khi xuất, không bàn giao
   kèm lời xin lỗi.
6. **QA cả deck bằng contact sheet, kèm đo bề mặt bằng code.** Đây là cách
   duy nhất thấy được khuôn lặp lại, nhịp mật độ phẳng và ảnh biến mất sau
   trang mười. Nếu hơn một phần ba số trang dùng cùng một bố cục, quay lại
   bước 3 cho những trang dữ liệu không đòi bố cục đó. Đồng thời in bảng đo
   cho từng trang — tỷ lệ trắng, tỷ lệ nhạt, diện tích neo — và đối chiếu
   phép đo trong `references/qa-checklist.md`: nền trắng là chuẩn nên tỷ lệ
   trắng không còn là lỗi; thứ bị bắt là trang thiếu điểm nhấn thật (gần như
   không có vùng đậm hay màu bão hòa) và chuỗi trang như vậy. Số đo không thay
   mắt, nhưng nó bắt đúng thứ mắt quen dần sau trang thứ mười: phần sau của
   deck mất dần hình.
7. **Gắn thẳng vào PPTX/PDF**, giữ nguyên trang còn lại ở chất lượng gốc, không
   ghi đè file người dùng gửi, lưu bản sao trước đợt sửa lớn. Thêm/bớt slide
   thì dựng lại mục lục từ tiêu đề thật.
8. **Xuất hai bản:** gốc cho in, nhẹ để gửi (tối đa 1920 px, JPEG 90; nói rõ
   bản nhẹ là bản ảnh, không copy chữ được).
9. **Danh sách rà soát chốt bản cuối:** chênh lệch số, tài liệu thiếu, quyết
   định chờ người dùng. Họ chốt phạm vi sửa hẹp thì không tự mở rộng.

## 11. Cách báo cáo lại

Ngắn gọn, tiếng Việt, thẳng vào sản phẩm: trang đã làm gì, điểm nhấn đáng giá
nhất, file ở đâu. Cảnh báo thẳng số lệch, tài liệu thiếu, brief lệch gốc, câu
hỏi người đọc kỹ chắc chắn sẽ đặt mà báo cáo chưa trả lời. Người dùng chỉ lỗi
bằng ảnh chụp thì nhận lỗi, sửa ngay, cho thấy bản mới khác ở đâu. Đừng trình
bày bộ số do mình đề xuất như thể họ đã duyệt.

## Bằng chứng đằng sau hệ thống này

Taxonomy và các luật ở trên không rút từ lý thuyết. Chúng được kiểm chứng bằng
cách render và xem tận mắt nhiều PDF báo cáo hoàn chỉnh thuộc các ngành và loại
tài liệu khác nhau — doanh nghiệp sản xuất, doanh nghiệp dịch vụ hạ tầng, cập
nhật quý, triển vọng vĩ mô — cùng một vòng đánh giá lại một deck doanh nghiệp
38 trang theo đúng 13 loại slide. Skill chỉ giữ phương pháp và bố cục; số liệu
và ảnh trang không đi kèm.

Ba bài học đắt nhất từ vòng xem đó:

**Hệ màu đổi theo tài liệu, kể cả khi cùng một nhà phát hành.** Thương hiệu giữ
một gốc; ngành quyết định màu nhấn, chất liệu ảnh và mật độ; loại tài liệu khác
hẳn (outlook vĩ mô) được phép đổi cả gốc, bỏ xanh doanh nghiệp để lấy đỏ mận,
kem, serif lớn và ảnh đen trắng.

**Có hai trường phái thân báo cáo, và phải chọn có ý thức.** Phân tích dẫn
(nhận định + chữ ở một phần ba trên, bằng chứng ở dưới) mạnh ở lập luận đầy đủ
và dễ rà soát số; hình dẫn (một hình lớn chiếm trang, chữ quanh hình) mạnh ở
trí nhớ và trình bày. Mặc định là phân tích dẫn. Hình dẫn dành cho trang có một
hình đáng chiếm trọn trang — chuỗi giá trị, isometric nhà máy, bản đồ thương
mại, ma trận độ nhạy lớn — không phải mặc định cho mọi trang tài chính.

**Khuôn lặp lại là lỗi khó thấy nhất khi xem từng trang.** Từng trang riêng lẻ
đều sạch, nhưng contact sheet cho thấy hai panel bằng nhau chạy suốt ba mươi
trang, biểu đồ ba cột phình to để lấp panel, và ảnh biến mất sau phần giới
thiệu. Vì vậy QA cả deck là bước bắt buộc, không phải bước tùy chọn khi còn
thời gian.

Mật độ cũng đổi theo loại tài liệu: outlook ít đồ thị nhất và nhiều chữ nhất,
cập nhật quý dày bảng nhất, deck infographic ít chữ nhất trên mỗi trang nhưng
nhiều trang nhất cho cùng một luận điểm. Chọn mật độ theo cách tài liệu sẽ được
đọc — in và đọc kỹ, gửi email, hay trình bày — và nói rõ lựa chọn đó với người
dùng khi bắt đầu.

## Phần đầu bắt buộc có hai trang riêng: tóm tắt và luận điểm đầu tư

1. **Tóm tắt nội dung/khuyến nghị** là tổng hợp nắm trong 30 giây: quan điểm, KPI, định giá, quá trình hoặc trạng thái doanh nghiệp.
2. **Luận điểm đầu tư** là lập luận ngay sau đó: vì sao cổ phiếu đáng quan tâm hoặc chưa, 3–4 trụ luận điểm mỗi trụ có bằng chứng số và cơ chế, điều thị trường đang định giá sai hoặc chưa phản ánh, catalyst viết như động lực sắp tới.

Trang luận điểm không lặp KPI của tóm tắt dưới dạng khác. Khi pipeline không có khuyến nghị của chuyên gia, luận điểm phải nói rõ giới hạn mô hình và đi kèm điều kiện kiểm chứng/sai thay vì tự đưa mua/bán. Thiếu dữ liệu có nguồn cho luận điểm thì ghi lý do bỏ trang, không bịa lập luận từ KPI.

### Giọng văn luận điểm: tích cực dứt khoát, rủi ro tách riêng

Mặc định trang luận điểm viết theo hướng tích cực dứt khoát: khẳng định rõ vì sao là cơ hội, mỗi trụ là câu khẳng định có bằng chứng số và cơ chế, không nước đôi ("có thể nhưng...", "cần theo dõi thêm"). Rủi ro, yếu tố bất lợi và điều kiện làm luận điểm sai nằm ở phần rủi ro riêng, không pha vào luận điểm. Ranh giới trung thực không đổi: số không bịa, giả định ở trang định giá, giới hạn mô hình ở trang định giá/công bố — giới hạn không bị giấu khỏi báo cáo, chúng chỉ không nằm trong trang luận điểm. Khi người dùng chỉ định quan điểm khác cho một mã cụ thể (ví dụ THEO DÕI), luận điểm theo quan điểm đó.

## Thuật ngữ trên mặt báo cáo: ưu tiên tiếng Việt

- Mặt báo cáo (tiêu đề, nhãn biểu đồ, chú thích, mục lục, đoạn văn) ưu tiên tiếng Việt: peers là doanh nghiệp so sánh, catalyst là sự kiện xúc tác, governance là quản trị doanh nghiệp, driver là động lực, proxy là biến đại diện, free float là cổ phiếu tự do chuyển nhượng. Bảng quy đổi đầy đủ và danh sách quét QA nằm ở `references/thuat-ngu-viet-hoa.md`, đọc file đó trước khi viết chữ trên trang.

- Chỉ giữ tiếng Anh cho tên riêng và viết tắt phổ biến không có bản dịch gọn (DCF, WACC, EPS, P/E, P/B, EV/EBITDA, Qc/Qm/Pc, MW, kWh). Thuật ngữ kỹ thuật còn lại ghi rõ nghĩa tiếng Việt ngay cạnh lần đầu xuất hiện.

- Tên file, tên biến, mã nguồn và ghi chú nội bộ giữ tiếng Anh bình thường; quy tắc chỉ áp cho chữ người đọc nhìn thấy. Trong tài liệu skill, tên loại biểu đồ ghi tiếng Việt trước, tiếng Anh trong ngoặc một lần để tra cứu; nhãn trên trang chỉ dùng tiếng Việt.

- QA trước khi xuất: quét text PDF với danh sách thuật ngữ cấm trong `references/thuat-ngu-viet-hoa.md`, kết quả phải bằng 0 (trừ tên riêng và viết tắt được giữ). Còn thuật ngữ tiếng Anh trên mặt báo cáo là lỗi chặn xuất, sửa chữ chứ không thu nhỏ hay giấu nhãn.
