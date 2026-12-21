# Ví dụ: BSR — báo cáo tự động từ một mã cổ phiếu (v5, 31 trang, format chung linh hoạt)

**Đây là bản mẫu tự động để trình diễn một hệ thống thiết kế báo cáo phân tích. Nó không phải khuyến nghị mua, bán hay nắm giữ, không phải báo cáo phát hành chính thức của bất kỳ tổ chức nào, không mang thương hiệu hay logo của công ty chứng khoán nào, không có giá mục tiêu của pipeline và chưa được chuyên gia phân tích nào phê duyệt.**

Số liệu lấy từ nguồn công khai (Vietcap IQ, CafeF, VNDIRECT, Yahoo Finance, công bố và báo cáo tài chính gốc của doanh nghiệp, báo cáo công ty chứng khoán được trích kèm tên bên đó và ngày báo cáo), thu thập tới 21/12/2026, giá tính đến 18/12/2026. Chi tiết từng nguồn, chỗ hai nguồn lệch nhau và khoảng trống dữ liệu nằm ở [`ghi-chu-nguon-va-gioi-han.md`](ghi-chu-nguon-va-gioi-han.md). Bản v5 chỉ nâng cấp trình bày từ đúng dữ liệu và mô hình đã kiểm chứng ở các bản trước; số liệu tài chính không đổi.

Giới hạn đã biết phải đọc kèm mọi con số định giá: DCF chưa trừ tổng mức đầu tư dự án nâng cấp mở rộng Dung Quất (36.397 tỷ đồng, capex này cũng chưa đi kèm công suất tăng thêm trong mô hình), biên EBIT chỉ là proxy của crack spread sau chi phí vận hành và lãi/lỗ tồn kho chứ không phải GRM công bố, WACC dùng thành phần mặc định, và các kỳ chưa đối chiếu báo cáo tài chính gốc vẫn theo API. Ba kịch bản trong báo cáo là phép dịch giả định biên thành giá trị, không gán xác suất và không bình quân thành giá mục tiêu.

Ảnh trong báo cáo là **minh họa nguyên lý bằng AI**: mọi hạng mục phải kiểm chứng tồn tại, cơ chế và trạng thái ở doanh nghiệp trước khi vẽ — dầu thô vào qua phao SPM ngoài khơi chứ không qua cầu cảng, cảng 6 bến của BSR chỉ xuất sản phẩm, mặt bằng nâng cấp còn trống — nhưng sơ đồ vẫn không phải mặt bằng đo đạc và ảnh không phải bằng chứng tiến độ. Chữ, số, mũi tên, chấm đánh số và biểu đồ đều do code vẽ; ảnh không mang chữ, số hay logo.

## v5 thay đổi gì so với v4

1. **Format chung linh hoạt, lần áp dụng đầu tiên.** Chuẩn ở [`skills/equity-research-infographic/references/format-chung-linh-hoat.md`](../../skills/equity-research-infographic/references/format-chung-linh-hoat.md) cố định khả năng đọc chứ không cố định bố cục: thang typography theo vai trò được phán xét bằng px hiệu dụng khi xem toàn trang, tương phản theo bề mặt, ngân sách diện tích và số từ theo loại trang. Chữ nhỏ nhất toàn deck là 15,0 px ở 1920×1080 và 10,0 px ở 1280×720, và đó là dòng nguồn — thân chữ và nhãn nằm trên mức đó. Ngành và loại slide vẫn quyết định hình, màu và cách chia đất, nên trang ngân hàng dùng cùng chuẩn này sẽ không trông giống trang nhà máy lọc dầu.
2. **Nền, chart và bảng theo chuẩn editorial.** Trắng phẳng không còn là mặc định: QA đo pixel thật cho cả deck ở mức 14,3% trắng/gần trắng, 34,5% xám nhạt, 18,3% đậm và 13,8% màu bão hòa, không trang nào bị xếp là trang nhạt và chuỗi trang nhạt dài nhất bằng 0. Thân báo cáo đi theo bản đồ bề mặt (kem ấm cho tóm tắt, lạnh cho doanh nghiệp, cát cho tài chính, xô thơm cho dự phóng/định giá, hồng nhạt cho rủi ro), chart có một điểm nhấn màu với nhãn trực tiếp và mốc tham chiếu, bảng bỏ lưới xám đều để lấy dải đầu cột và phân cấp thật.
3. **QA hai độ phân giải kèm cảnh báo còn lại.** Mọi trang được kiểm toàn trang ở 1920×1080 (điều kiện đọc chính) và 1280×720 (điều kiện sàn, nơi nhãn trục mất nét trước tiên), không zoom. Máy đo bề mặt, chữ nhỏ nhất, tràn và cắt chữ, layout lặp, phân bố hình và nhất quán mô hình; nó vẫn báo cảnh báo thật ở bản này — họ layout phân tích chạy dài ở chương tài chính, ba asset ảnh lặp ba lần, vài dòng phụ bị ép — và các cảnh báo đó được giữ trong QA thay vì giấu đi. Phần máy không kiểm được, như chất lượng lập luận nhân quả hay số có khớp BCTC gốc, vẫn cần mắt người.

## Bản mẫu chứng minh điều gì

1. **Pipeline tự thu thập.** Từ một mã, hệ thống lấy hồ sơ, báo cáo tài chính năm và quý, cổ đông, giá và VN-Index, đối chiếu chéo hai nguồn rồi dựng mô hình có công thức sống với ba kịch bản định giá. Lớp đối chiếu báo cáo tài chính gốc đã bắt được một lỗi ánh xạ nợ vay thật trong đợt chạy này, và lỗi đó được ghi lại trong ghi chú nguồn thay vì giấu đi. Phần nghiên cứu định tính (dự án, lịch sử, công ty con) là một file có nguồn làm riêng, không phải số bịa ra khi API thiếu.
2. **Thiết kế thích ứng theo nội dung, 31 trang.** Sector Profile của ngành lọc hóa dầu chọn KPI, palette và trang nên có; mỗi loại trang dùng một bố cục riêng — bìa tràn trang, tóm tắt dạng quá trình, luận điểm đầu tư riêng ngay sau tóm tắt, hệ thống nhà máy đánh số, chuỗi giá trị có ảnh vật thể, org chart kèm luồng vận hành, timeline, SWOT quanh chủ thể trung tâm, trang phân tích với hai vùng bằng chứng theo trọng số, football field, heatmap độ nhạy, dashboard rủi ro có ngưỡng. Layout dùng nhiều nhất chỉ chiếm 4/31 trang (13%); 21/26 trang nội dung có hình mang thông tin (81%) và chuỗi khô dài nhất là 3 trang, đúng ba trang định giá mà hình nhà máy không chứng minh được gì.
3. **Ba lớp trên trang tài sản và cấu trúc.** Ảnh mang thông tin ở trên, chuỗi đọc đánh số ở giữa, dải "đọc thế nào / ý nghĩa" chạm dòng tài chính cụ thể ở cuối, theo [`skills/equity-research-infographic/references/mau-truc-quan-anh-va-luan-diem.md`](../../skills/equity-research-infographic/references/mau-truc-quan-anh-va-luan-diem.md).
4. **Bìa hòa vào background.** Ảnh nhà máy hiện dần ra khỏi chính màu nền bằng mặt nạ alpha, tông màu được kéo về màu chủ đạo và độ sáng vùng chữ được đo để tự tăng scrim khi cần. Không mép cắt cứng, không khung ảnh dán lên nền.

## Trang tiêu biểu

Repo này chỉ giữ file văn bản, nên PDF 31 trang và PNG không nằm ở đây — mỗi trang dưới đây là một SVG nhúng ảnh trang, GitHub hiển thị trực tiếp ở khổ 1920×1080 (bản gốc 3840×2160). Mười ba trang v5 thay toàn bộ bộ trang cũ, và số trong tên file là số trang thật của v5.

| Trang | Chứng minh điều gì |
|---|---|
| [01 — Bìa](trang-mau/01-bia.svg) | Ảnh ngành hòa trực tiếp vào background, ít chữ |
| [03 — Tóm tắt](trang-mau/03-tom-tat.svg) | Tổng hợp trong 30 giây: quá trình ba trạng thái, KPI, ba kịch bản |
| [04 — Luận điểm đầu tư](trang-mau/04-luan-diem-dau-tu.svg) | Lập luận riêng và dứt khoát: bốn trụ có cơ chế, khoảng giá trị chưa trừ capex, catalyst; rủi ro ở phần riêng |
| [06 — Hệ thống nhà máy](trang-mau/06-he-thong-nha-may.svg) | Luồng hơn 10 km đường ống giữa hai vịnh, nhãn km trên từng tuyến |
| [07 — Chuỗi giá trị](trang-mau/07-chuoi-gia-tri.svg) | Ảnh vật thể thật từng nút, mũi tên phân biệt luồng |
| [08 — Cơ cấu và hệ sinh thái](trang-mau/08-co-cau.svg) | Org chart có ảnh từng đơn vị; đơn vị đã ra khỏi hợp nhất cố tình không có ảnh nhà máy |
| [10 — Dự án và kỳ bảo dưỡng](trang-mau/10-du-an.svg) | Mặt bằng đã san lấp đúng trạng thái thật, không dựng thép tương lai thành hiện tại |
| [12 — Phân tích SWOT](trang-mau/12-swot.svg) | Bốn ô quanh chủ thể trung tâm, mỗi ô một chất liệu ngành |
| [19 — Bảng cân đối và đòn bẩy](trang-mau/19-bang-can-doi.svg) | Cân đối hai phía đọc được ở 1280: stacked bar, đòn bẩy và vật thể neo khoản mục |
| [23 — Dự phóng và giả định](trang-mau/23-du-phong.svg) | Giả định hiện rõ cạnh kết quả, đổi một giả định là đổi toàn bộ kết quả |
| [25 — Heatmap độ nhạy](trang-mau/25-heatmap-do-nhay.svg) | Ma trận 5×5 là hình lớn nhất phần sau; ô trung tâm và thang màu tự giải thích |
| [26 — Thị trường đang kỳ vọng gì](trang-mau/26-thi-truong-ky-vong.svg) | Quan điểm từng CTCK kèm ngày báo cáo, không gộp thành đồng thuận bịa |
| [28 — Rủi ro và điều kiện kiểm chứng](trang-mau/28-rui-ro.svg) | Dashboard rủi ro có ngưỡng kiểm chứng, gồm giới hạn capex của DCF |

![Bìa](trang-mau/01-bia.svg)

![Tóm tắt một trang](trang-mau/03-tom-tat.svg)

![Luận điểm đầu tư](trang-mau/04-luan-diem-dau-tu.svg)

![Hệ thống nhà máy](trang-mau/06-he-thong-nha-may.svg)

![Bảng cân đối và đòn bẩy](trang-mau/19-bang-can-doi.svg)

![Dự phóng và giả định](trang-mau/23-du-phong.svg)

![Heatmap độ nhạy](trang-mau/25-heatmap-do-nhay.svg)

![Rủi ro và điều kiện kiểm chứng](trang-mau/28-rui-ro.svg)

## Mô hình dạng CSV

[`mo-hinh-csv/`](mo-hinh-csv/) là bảy sheet của mô hình Excel xuất thành CSV, **giữ nguyên công thức** chứ không phải giá trị dán cứng: nguồn và cảnh báo, lịch sử BCTC, chỉ số, giả định, dự phóng 3 năm, định giá, độ nhạy. Mô hình chỉ chứa số liệu công khai và giả định hiện rõ, và không đổi ở v5 vì đợt này chỉ nâng trình bày.

Một lưu ý khi dựng lại: công thức tham chiếu sheet theo tên tiếng Việt gốc (`'Giả định'!$B$6`, `'Lịch sử BCTC'`, …). Muốn Excel hay LibreOffice tính được, hãy nhập bảy CSV vào một workbook rồi đặt tên sheet lần lượt là `Nguồn & cảnh báo`, `Lịch sử BCTC`, `Chỉ số`, `Giả định`, `Dự phóng 3 năm`, `Định giá`, `Độ nhạy`. Định dạng số và màu của bản Excel không đi theo CSV.

Đầu tư cổ phiếu có rủi ro mất vốn, và quyết định thuộc về người đọc sau khi đã kiểm chứng độc lập.
