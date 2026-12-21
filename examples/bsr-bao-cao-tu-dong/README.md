# Ví dụ: BSR — báo cáo tự động từ một mã cổ phiếu (v7, 34 trang, nền trắng + cổng chặn chữ)

**Đây là bản mẫu tự động để trình diễn một hệ thống thiết kế báo cáo phân tích. Nó không phải khuyến nghị mua, bán hay nắm giữ, không phải báo cáo phát hành chính thức của bất kỳ tổ chức nào, không mang thương hiệu hay logo của công ty chứng khoán nào, không có giá mục tiêu của pipeline và chưa được chuyên gia phân tích nào phê duyệt.**

Số liệu lấy từ nguồn công khai (Vietcap IQ, CafeF, VNDIRECT, Yahoo Finance, công bố và báo cáo tài chính gốc của doanh nghiệp, báo cáo công ty chứng khoán được trích kèm tên bên đó và ngày báo cáo), thu thập tới 21/12/2026, giá tính đến 18/12/2026. Chi tiết từng nguồn, chỗ hai nguồn lệch nhau và khoảng trống dữ liệu nằm ở [`ghi-chu-nguon-va-gioi-han.md`](ghi-chu-nguon-va-gioi-han.md). Bản v7 chỉ nâng cấp trình bày và kiểm chất lượng từ đúng dữ liệu và mô hình đã kiểm chứng ở các bản trước; số liệu tài chính không đổi, nên ghi chú nguồn và bảy CSV mô hình giữ nguyên.

Giới hạn đã biết phải đọc kèm mọi con số định giá: DCF chưa trừ tổng mức đầu tư dự án nâng cấp mở rộng Dung Quất (36.397 tỷ đồng, capex này cũng chưa đi kèm công suất tăng thêm trong mô hình), biên EBIT chỉ là proxy của crack spread sau chi phí vận hành và lãi/lỗ tồn kho chứ không phải GRM công bố, WACC dùng thành phần mặc định, và các kỳ chưa đối chiếu báo cáo tài chính gốc vẫn theo API. Ba kịch bản trong báo cáo là phép dịch giả định biên thành giá trị, không gán xác suất và không bình quân thành giá mục tiêu.

Ảnh trong báo cáo là **minh họa nguyên lý bằng AI**: mọi hạng mục phải kiểm chứng tồn tại, cơ chế và trạng thái ở doanh nghiệp trước khi vẽ — dầu thô vào qua phao SPM ngoài khơi chứ không qua cầu cảng, cảng 6 bến của BSR chỉ xuất sản phẩm, mặt bằng nâng cấp còn trống — nhưng sơ đồ vẫn không phải mặt bằng đo đạc và ảnh không phải bằng chứng tiến độ. Chữ, số, mũi tên, chấm đánh số và biểu đồ đều do code vẽ; ảnh không mang chữ, số hay logo.

## v7 thay đổi gì so với v5

1. **Nền trắng sạch là chuẩn, màu nằm ở panel, ảnh, chart và icon.** Bản v5 sơn nền theo chương để tránh nhạt nhòa, nhưng cách đó làm cả deck nặng và màu mất vai trò ngữ nghĩa. v7 quay về nền trắng cho thân báo cáo rồi giải quyết đúng gốc vấn đề nhạt: mỗi trang phải khai điểm nhấn của mình trên bản đồ bề mặt — panel đậm, ảnh quy trình đúng bước, icon nét mảnh vẽ bằng code, chart có một điểm nhấn màu — và QA đo điểm nhấn bằng pixel thật thay vì đánh rớt tỷ lệ trắng. Số đo cả deck: 62,7% trắng/gần trắng, 12,7% đậm, 9,7% màu bão hòa. Ba trang vẫn bị cảnh báo thiếu điểm nhấn (05 hồ sơ, 32 và 33 nguồn) và cảnh báo đó được giữ trong QA chứ không giấu.
2. **Cổng chặn chữ: 0 lỗi thì PDF mới tồn tại.** Code kiểm mọi đoạn chữ đã vẽ — cắt, chồng, tràn khỏi vùng, dưới sàn cỡ chữ — và ném lỗi rõ thay vì xuất một PDF có chữ bị cụt. Bản thử v6 với cỡ chữ lớn hơn có nhiều đoạn bị cắt hơn v5; v7 biên tập lại và chia trang để trả món nợ đó thay vì thu nhỏ chữ. Kết quả: **0 lỗi cắt/chồng/tràn**, chữ nhỏ nhất toàn deck 16,5 px ở 1920×1080 và 11,0 px ở 1280×720, và đó là dòng nguồn.
3. **31 trang thành 34 vì chia thay vì ép.** Dự án tách thành "đang ở bước nào" (10) và "bảo dưỡng, tài trợ và hai mốc vận hành" (11); rủi ro tách thành "rủi ro đo được" (29) và "sự kiện chờ công bố" (30); nguồn cũng được nới đất. Layout dùng nhiều nhất chỉ chiếm 4/34 trang (12%), 22/28 trang nội dung có hình mang thông tin (79%) và chuỗi khô dài nhất vẫn là ba trang định giá, nơi hình nhà máy không chứng minh được gì.
4. **Phần đúng của hướng thử nghiệm v6 đã vào chuẩn chính.** Ô trống tường minh cho năm dở dang, minh họa quy trình liền mạch, bỏ bóng thẻ, gạch chéo cột dự phóng, cỡ chữ mục tiêu thay vì chỉ sàn. Hai trang thử, minh họa rời và bộ icon SVG của hướng đó vẫn nằm ở [`v6/`](v6/) như tài liệu tham chiếu, cùng [`references/editorial-v6.md`](../../skills/equity-research-infographic/references/editorial-v6.md) và [`references/visuals-by-business.md`](../../skills/equity-research-infographic/references/visuals-by-business.md) về chọn hình theo mô hình kinh doanh.

## Bản mẫu chứng minh điều gì

1. **Pipeline tự thu thập.** Từ một mã, hệ thống lấy hồ sơ, báo cáo tài chính năm và quý, cổ đông, giá và VN-Index, đối chiếu chéo hai nguồn rồi dựng mô hình có công thức sống với ba kịch bản định giá. Lớp đối chiếu báo cáo tài chính gốc đã bắt được một lỗi ánh xạ nợ vay thật trong đợt chạy này, và lỗi đó được ghi lại trong ghi chú nguồn thay vì giấu đi. Phần nghiên cứu định tính (dự án, lịch sử, công ty con) là một file có nguồn làm riêng, không phải số bịa ra khi API thiếu.
2. **Thiết kế thích ứng theo nội dung, 34 trang.** Sector Profile của ngành lọc hóa dầu chọn KPI, palette và trang nên có; mỗi loại trang dùng một bố cục riêng — bìa tràn trang, tóm tắt dạng quá trình, luận điểm đầu tư riêng ngay sau tóm tắt, hệ thống nhà máy đánh số, chuỗi giá trị có ảnh vật thể, org chart kèm luồng vận hành, timeline, SWOT quanh chủ thể trung tâm, trang phân tích với hai vùng bằng chứng theo trọng số, football field, heatmap độ nhạy, rủi ro có ngưỡng. Trang ngân hàng dùng cùng chuẩn nền trắng và cổng chặn chữ này sẽ không trông giống trang nhà máy lọc dầu.
3. **Ba lớp trên trang tài sản và cấu trúc.** Ảnh mang thông tin ở trên, chuỗi đọc đánh số ở giữa, dải "đọc thế nào / ý nghĩa" chạm dòng tài chính cụ thể ở cuối, theo [`skills/equity-research-infographic/references/mau-truc-quan-anh-va-luan-diem.md`](../../skills/equity-research-infographic/references/mau-truc-quan-anh-va-luan-diem.md).
4. **Bìa hòa vào background.** Ảnh nhà máy hiện dần ra khỏi chính màu nền bằng mặt nạ alpha, tông màu được kéo về màu chủ đạo và độ sáng vùng chữ được đo để tự tăng scrim khi cần. Không mép cắt cứng, không khung ảnh dán lên nền.

## Trang tiêu biểu

Repo này chỉ giữ file văn bản, nên PDF 34 trang và PNG không nằm ở đây — mỗi trang dưới đây là một SVG nhúng ảnh trang ở khổ 1280×720 — đúng điều kiện đọc sàn của QA, bản gốc 3840×2160. Bộ hiển thị giữ 13 trang vì máy chủ từ chối một lần đẩy lớn hơn (HTTP 413 ở 5,9 MB); trang 27 thị trường kỳ vọng và 30 sự kiện chờ công bố được mô tả trong văn bản nhưng không có file hiển thị ở đây. Số trong tên file là số trang thật của v7; sáu file mang số trang v5 cũ đã được thay bằng thông báo trỏ sang trang v7 tương ứng, vì công cụ đẩy không xóa được file.

| Trang | Chứng minh điều gì |
|---|---|
| [01 — Bìa](trang-mau/01-bia.svg) | Ảnh ngành hòa trực tiếp vào background, ít chữ |
| [03 — Tóm tắt](trang-mau/03-tom-tat.svg) | Tổng hợp trong 30 giây trên nền trắng: quá trình, KPI có icon, ba kịch bản |
| [04 — Luận điểm đầu tư](trang-mau/04-luan-diem-dau-tu.svg) | Lập luận riêng và dứt khoát; rủi ro ở phần riêng |
| [06 — Hệ thống nhà máy](trang-mau/06-he-thong-nha-may.svg) | Luồng hơn 10 km đường ống giữa hai vịnh, minh họa liền mạch |
| [07 — Chuỗi giá trị](trang-mau/07-chuoi-gia-tri.svg) | Ảnh vật thể thật từng nút, mũi tên phân biệt luồng |
| [08 — Cơ cấu và hệ sinh thái](trang-mau/08-co-cau.svg) | Org chart có ảnh từng đơn vị |
| [10 — Dự án nâng cấp: đang ở bước nào](trang-mau/10-du-an.svg) | Mặt bằng đã san lấp đúng trạng thái thật, không dựng thép tương lai thành hiện tại |
| [11 — Bảo dưỡng, tài trợ và hai mốc vận hành](trang-mau/11-bao-duong-tai-tro.svg) | Trang mới khi chia dự án làm hai thay vì ép chữ |
| [13 — Phân tích SWOT](trang-mau/13-swot.svg) | Bốn ô quanh chủ thể trung tâm |
| [20 — Cân đối và đòn bẩy](trang-mau/20-bang-can-doi.svg) | Cân đối hai phía đọc được ở 1280 |
| [24 — Dự phóng và giả định](trang-mau/24-du-phong.svg) | Ô trống cho năm dở dang, giả định hiện rõ cạnh kết quả |
| [26 — Độ nhạy định giá](trang-mau/26-heatmap-do-nhay.svg) | Ma trận 5×5 là hình lớn nhất phần sau |
| [29 — Rủi ro đo được](trang-mau/29-rui-ro-do-duoc.svg) | Thang ngưỡng và chỉ tiêu theo dõi |

![Bìa](trang-mau/01-bia.svg)

![Tóm tắt một trang](trang-mau/03-tom-tat.svg)

![Luận điểm đầu tư](trang-mau/04-luan-diem-dau-tu.svg)

![Hệ thống nhà máy](trang-mau/06-he-thong-nha-may.svg)

![Dự án nâng cấp](trang-mau/10-du-an.svg)

![Cân đối và đòn bẩy](trang-mau/20-bang-can-doi.svg)

![Dự phóng và giả định](trang-mau/24-du-phong.svg)

![Độ nhạy định giá](trang-mau/26-heatmap-do-nhay.svg)

## Mô hình dạng CSV

[`mo-hinh-csv/`](mo-hinh-csv/) là bảy sheet của mô hình Excel xuất thành CSV, **giữ nguyên công thức** chứ không phải giá trị dán cứng: nguồn và cảnh báo, lịch sử BCTC, chỉ số, giả định, dự phóng 3 năm, định giá, độ nhạy. Mô hình chỉ chứa số liệu công khai và giả định hiện rõ, và không đổi ở v7 vì đợt này chỉ nâng trình bày và QA.

Một lưu ý khi dựng lại: công thức tham chiếu sheet theo tên tiếng Việt gốc (`'Giả định'!$B$6`, `'Lịch sử BCTC'`, …). Muốn Excel hay LibreOffice tính được, hãy nhập bảy CSV vào một workbook rồi đặt tên sheet lần lượt là `Nguồn & cảnh báo`, `Lịch sử BCTC`, `Chỉ số`, `Giả định`, `Dự phóng 3 năm`, `Định giá`, `Độ nhạy`. Định dạng số và màu của bản Excel không đi theo CSV.

Đầu tư cổ phiếu có rủi ro mất vốn, và quyết định thuộc về người đọc sau khi đã kiểm chứng độc lập.
