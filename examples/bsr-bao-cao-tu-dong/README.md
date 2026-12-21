# Ví dụ: BSR — báo cáo tự động từ một mã cổ phiếu (v4, hình xuyên suốt và hạng mục kiểm chứng)

**Đây là bản mẫu tự động để trình diễn một hệ thống thiết kế báo cáo phân tích. Nó không phải khuyến nghị mua, bán hay nắm giữ, không phải báo cáo phát hành chính thức của bất kỳ tổ chức nào, không mang thương hiệu hay logo của công ty chứng khoán nào, không có giá mục tiêu của pipeline và chưa được chuyên gia phân tích nào phê duyệt.**

Số liệu lấy từ nguồn công khai (Vietcap IQ, CafeF, VNDIRECT, Yahoo Finance, công bố và báo cáo tài chính gốc của doanh nghiệp, báo cáo công ty chứng khoán được trích kèm tên bên đó và ngày báo cáo), thu thập tới 21/12/2026, giá tính đến 18/12/2026. Chi tiết từng nguồn, chỗ hai nguồn lệch nhau và khoảng trống dữ liệu nằm ở [`ghi-chu-nguon-va-gioi-han.md`](ghi-chu-nguon-va-gioi-han.md).

Giới hạn đã biết phải đọc kèm mọi con số định giá: DCF chưa trừ tổng mức đầu tư dự án nâng cấp mở rộng Dung Quất (36.397 tỷ đồng) và chưa cộng công suất tăng thêm, biên EBIT chỉ là proxy của crack spread sau chi phí vận hành và lãi/lỗ tồn kho chứ không phải GRM công bố, WACC dùng thành phần mặc định, và các kỳ chưa đối chiếu báo cáo tài chính gốc vẫn theo API. Ba kịch bản trong báo cáo là phép dịch giả định biên thành giá trị, không gán xác suất và không bình quân thành giá mục tiêu.

Ảnh trong báo cáo là **minh họa nguyên lý bằng AI**: mọi hạng mục phải kiểm chứng tồn tại, cơ chế và trạng thái ở doanh nghiệp trước khi vẽ — dầu thô vào qua phao SPM ngoài khơi chứ không qua cầu cảng, cảng 6 bến của BSR chỉ xuất sản phẩm, mặt bằng nâng cấp còn trống — nhưng sơ đồ vẫn không phải mặt bằng đo đạc và ảnh không phải bằng chứng tiến độ. Chữ, số, mũi tên, chấm đánh số và biểu đồ đều do code vẽ; ảnh không mang chữ, số hay logo.

## Bản mẫu chứng minh điều gì

1. **Pipeline tự thu thập.** Từ một mã, hệ thống lấy hồ sơ, báo cáo tài chính năm và quý, cổ đông, giá và VN-Index, đối chiếu chéo hai nguồn rồi dựng mô hình có công thức sống với ba kịch bản định giá. Lớp đối chiếu báo cáo tài chính gốc đã bắt được một lỗi ánh xạ nợ vay thật trong đợt chạy này, và lỗi đó được ghi lại trong ghi chú nguồn thay vì giấu đi. Phần nghiên cứu định tính (dự án, lịch sử, công ty con) là một file có nguồn làm riêng, không phải số bịa ra khi API thiếu.
2. **Thiết kế thích ứng theo nội dung.** Sector Profile của ngành lọc hóa dầu chọn KPI, palette và trang nên có; mỗi loại trang dùng một bố cục riêng — bìa tràn trang, tóm tắt dạng quá trình, hệ thống nhà máy đánh số, chuỗi giá trị có ảnh vật thể, org chart kèm luồng vận hành, timeline, SWOT quanh chủ thể trung tâm, trang phân tích với hai vùng bằng chứng theo trọng số, football field, heatmap độ nhạy, dashboard rủi ro có ngưỡng. Bản v4 cuối có 31 trang, thêm trang Luận điểm đầu tư riêng ngay sau tóm tắt; 21/26 trang nội dung có hình mang thông tin và chuỗi khô dài nhất là 3 trang, so với 16 trang ở v3.
3. **Ba lớp trên trang tài sản và cấu trúc.** Ảnh mang thông tin ở trên, chuỗi đọc đánh số ở giữa, dải "đọc thế nào / ý nghĩa" chạm dòng tài chính cụ thể ở cuối. Đây là mẫu được đúc kết trong [`skills/equity-research-infographic/references/mau-truc-quan-anh-va-luan-diem.md`](../../skills/equity-research-infographic/references/mau-truc-quan-anh-va-luan-diem.md), và các trang 03, 05, 06, 07, 11 dưới đây là lần áp dụng đầu tiên của nó.
4. **Bìa hòa vào background.** Ảnh nhà máy hiện dần ra khỏi chính màu nền bằng mặt nạ alpha, tông màu được kéo về màu chủ đạo và độ sáng vùng chữ được đo để tự tăng scrim khi cần. Không mép cắt cứng, không khung ảnh dán lên nền.
5. **QA tự động kèm giới hạn thật.** Máy kiểm tràn chữ, chồng chữ, thiếu nguồn, layout lặp và tính nhất quán của mô hình; phần máy không kiểm được, như chất lượng lập luận hay số có khớp BCTC gốc, được ghi rõ thay vì giả vờ đã kiểm. Số liệu v4 không đổi so với bản trước vì v3 render lại từ đúng dữ liệu đã kiểm chứng, không dựng lại mô hình.

## Trang tiêu biểu

Repo này chỉ giữ file văn bản, nên PDF và PNG không nằm ở đây — mỗi trang dưới đây là một SVG nhúng ảnh trang, GitHub hiển thị trực tiếp ở khổ 1920×1080 (bản gốc 3840×2160).

| Trang | Chứng minh điều gì |
|---|---|
| [01 — Bìa](trang-mau/01-bia.svg) | Ảnh ngành hòa trực tiếp vào background, ít chữ |
| [03 — Tóm tắt](trang-mau/03-tom-tat.svg) | Tổng hợp trong 30 giây: quá trình ba trạng thái, KPI, ba kịch bản |
| [04 — Luận điểm đầu tư](trang-mau/04-luan-diem-dau-tu.svg) | Lập luận riêng: bốn trụ có cơ chế, khoảng giá trị chưa trừ capex, catalyst và điều kiện sai |
| [05 — Hệ thống nhà máy](trang-mau/05-he-thong-nha-may.svg) | Luồng hơn 10 km đường ống giữa hai vịnh, nhãn km trên từng tuyến |
| [09 — Dự án](trang-mau/09-du-an.svg) | Mặt bằng đã san lấp đúng trạng thái, bảo dưỡng tổng thể |
| [14 — Biên và crack](trang-mau/14-bien-crack.svg) | Vật thể sản phẩm mang crack từng mặt hàng |
| [17 — Tồn kho](trang-mau/17-ton-kho.svg) | Bể chứa neo 12.667 tỷ đồng tồn kho |
| [21 — Thuyết minh](trang-mau/21-thuyet-minh.svg) | Sản phẩm thật cạnh thanh doanh thu, hạng mục cạnh khoản thuyết minh |
| [06 — Chuỗi giá trị](trang-mau/06-chuoi-gia-tri.svg) | Ảnh vật thể thật từng nút, mũi tên phân biệt luồng |
| [07 — Cơ cấu và hệ sinh thái](trang-mau/07-co-cau.svg) | Org chart có ảnh từng đơn vị; đơn vị đã ra khỏi hợp nhất cố tình không có ảnh nhà máy |
| [11 — Phân tích SWOT](trang-mau/11-swot.svg) | Bốn ô quanh chủ thể trung tâm, mỗi ô một chất liệu ngành |
| [27 — Rủi ro và điều kiện kiểm chứng](trang-mau/27-rui-ro.svg) | Dashboard rủi ro có ngưỡng kiểm chứng, không phải danh sách chung chung |

![Bìa](trang-mau/01-bia.svg)

![Tóm tắt một trang](trang-mau/03-tom-tat.svg)

![Hệ thống nhà máy](trang-mau/05-he-thong-nha-may.svg)

![Chuỗi giá trị](trang-mau/06-chuoi-gia-tri.svg)

![Cơ cấu và hệ sinh thái](trang-mau/07-co-cau.svg)

![Phân tích SWOT](trang-mau/11-swot.svg)

![Rủi ro và điều kiện kiểm chứng](trang-mau/27-rui-ro.svg)

## Mô hình dạng CSV

[`mo-hinh-csv/`](mo-hinh-csv/) là bảy sheet của mô hình Excel xuất thành CSV, **giữ nguyên công thức** chứ không phải giá trị dán cứng: nguồn và cảnh báo, lịch sử BCTC, chỉ số, giả định, dự phóng 3 năm, định giá, độ nhạy. Mô hình chỉ chứa số liệu công khai và giả định hiện rõ.

Một lưu ý khi dựng lại: công thức tham chiếu sheet theo tên tiếng Việt gốc (`'Giả định'!$B$6`, `'Lịch sử BCTC'`, …). Muốn Excel hay LibreOffice tính được, hãy nhập bảy CSV vào một workbook rồi đặt tên sheet lần lượt là `Nguồn & cảnh báo`, `Lịch sử BCTC`, `Chỉ số`, `Giả định`, `Dự phóng 3 năm`, `Định giá`, `Độ nhạy`. Định dạng số và màu của bản Excel không đi theo CSV.

Đầu tư cổ phiếu có rủi ro mất vốn, và quyết định thuộc về người đọc sau khi đã kiểm chứng độc lập.
