# Sector Profile — xây trước mỗi báo cáo

Sector Profile là tài liệu đầu tiên của một báo cáo, trước Slide Plan, trước
palette, trước trang bìa. Nó trả lời: doanh nghiệp này kiếm tiền bằng cách
nào, biến số nào làm lợi nhuận đổi, và vì vậy báo cáo cần KPI, hình ảnh và
biểu đồ gì. Bỏ qua bước này là cách chắc chắn nhất để một báo cáo ngân hàng
trông như báo cáo nhà máy đổi tên cột.

Mười trường bắt buộc:

1. Mô hình kinh doanh
2. Chuỗi giá trị
3. Nguồn doanh thu
4. Nhóm chi phí
5. Chỉ tiêu vận hành (KPI)
6. Đòn bẩy tăng trưởng
7. Rủi ro đặc thù
8. Phương pháp định giá
9. Hệ hình ảnh
10. Biểu đồ ưu tiên

Sáu ngành dưới đây điền sẵn ở mức ngành. Việc của bạn là **cụ thể hóa cho
doanh nghiệp này** — nhà máy nào, phân khúc nào, dự án nào, lợi thế nào thật
sự có bằng chứng — và gạch bỏ những gì không áp dụng. Profile ngành sao chép
nguyên văn vào báo cáo là profile chưa làm. Ngành chưa có ở đây thì dùng mẫu
trống ở cuối file, và giữ profile đó lại cho lần sau.

Hướng palette trong từng profile là điểm khởi đầu, không phải luật; thương
hiệu đơn vị phát hành và slide master có thể ghi đè gốc màu, còn ngành quyết
định màu nhấn, chất liệu ảnh và mật độ.

Palette chưa xong khi nó mới có màu chủ đạo và màu nhấn. Mỗi báo cáo phải suy
ra **bộ bề mặt** từ ngành của nó, ghi thành giá trị màu thật: nền thân báo cáo
(kem từ chất liệu ấm của ngành, hoặc màu ngành rất nhạt khi chất liệu lạnh),
panel bằng chứng, panel đậm, nền dự phóng, nền rủi ro, thang heatmap hai đầu,
và màu chữ phụ cho từng bề mặt. Ngành vật liệu ấm (giấy, bất động sản) hợp
giấy kem và panel nâu nhạt; ngành lạnh (ngân hàng, chứng khoán, điện nước)
hợp nền xanh xám rất nhạt với panel navy đậm, không ép kem lên cho giống báo
cáo công nghiệp; năng lượng hợp nền thép nhạt, panel than chì và cam lò làm
điểm nhấn duy nhất. Bỏ bước này là lý do phổ biến nhất khiến deck kết thúc ở
trắng phẳng: khi không có bề mặt nào được định nghĩa sẵn, mỗi trang tự chọn
trắng. Chuẩn bề mặt ở SKILL.md mục 5, ngưỡng đo ở `qa-checklist.md`.

---

## 1. Giấy và bao bì

| Trường | Nội dung |
|---|---|
| Mô hình kinh doanh | Chế biến nguyên liệu sợi thành giấy cuộn, thường tích hợp xuống bao bì carton thành phẩm. Lợi nhuận là chênh lệch giá bán trừ nguyên liệu nhân với sản lượng, trừ chi phí cố định của nhà máy vốn lớn. Quy mô và hiệu suất sử dụng quyết định gần như mọi thứ |
| Chuỗi giá trị | Giấy thu hồi/bột giấy → nghiền, xeo, sấy → giấy cuộn (testliner, medium, kraftliner) → bán ngoài hoặc chuyển nội bộ → sóng carton, in, bế → thùng hộp → khách hàng thực phẩm, thủy sản, hàng tiêu dùng, xuất khẩu. Cảng và vận chuyển là khâu phụ có thể giữ biên |
| Nguồn doanh thu | Giấy cuộn bán ngoài, bao bì carton thành phẩm, xuất khẩu giấy, dịch vụ cảng/vận chuyển nếu có. Tách doanh thu theo sản lượng × giá bán từng mảng, không gộp |
| Nhóm chi phí | Nguyên liệu sợi (lớn nhất, biến động nhất), điện và hơi, hóa chất, khấu hao, nhân công, vận chuyển tới điểm giao. Chi phí tại điểm giao mới là thước cạnh tranh, không phải giá tại nhà máy |
| Chỉ tiêu vận hành | Công suất thiết kế và danh định, sản lượng, hiệu suất sử dụng, giá bán bình quân từng loại giấy, giá nguyên liệu và chênh lệch giá bán – nguyên liệu, định mức nguyên liệu/điện trên tấn thành phẩm, tỷ lệ tự chủ giấy cho mảng carton (ghi rõ mẫu số), biên gộp từng mảng, tồn kho và ngày tồn kho |
| Đòn bẩy tăng trưởng | Nhà máy mới và đường tăng tải, tích hợp dọc giữ biên hai khâu, thay thế nhập khẩu khi cầu vượt cung nội địa, cải thiện định mức, mở rộng khách hàng bao bì quanh cụm công nghiệp |
| Rủi ro đặc thù | Chênh lệch giá bán – nguyên liệu thu hẹp, giá giấy thu hồi nhập khẩu và tỷ giá, dự án chậm hoặc đội vốn, công suất ngành mới vào cùng lúc, điện và môi trường, khách hàng bao bì tập trung |
| Phương pháp định giá | DCF tách hiện hữu với dự án mới, EPS × P/E ở năm công suất ổn định, EV/EBITDA so peer khu vực, reverse DCF. Lợi nhuận chu kỳ thì dùng EPS giữa chu kỳ làm mốc kiểm chứng, đừng nhân bội số với EPS đỉnh |
| Hệ hình ảnh | Cuộn kraft tiền cảnh, máy xeo, kho giấy thu hồi, dây chuyền sóng carton, thùng in thành phẩm, cảng và xe container. Chất liệu ấm: nâu kraft, xanh nhà xưởng. Isometric nhà máy cho trang công suất |
| Biểu đồ ưu tiên | Sơ đồ luồng hai mảng (G), công suất xếp hạng ngành, sản lượng + giá bán, đường chênh lệch giá bán – nguyên liệu, waterfall biên, timeline dự án + đường tăng tải, bản đồ thương mại giấy, heatmap giá bán × giá nguyên liệu |

**Hướng palette:** xanh rừng đậm, vàng đồng, nâu kraft, kem. **Bẫy:** tỷ lệ tự
chủ và tỷ lệ chuyển nội bộ dùng hai mẫu số khác nhau; công suất thiết kế khác
sản lượng bán; lãi góp trên tấn khác biên gộp kế toán.

## 2. Ngân hàng

| Trường | Nội dung |
|---|---|
| Mô hình kinh doanh | Huy động vốn rẻ, phân bổ vào tín dụng và tài sản sinh lời, thu chênh lệch lãi cộng phí, trả giá bằng chi phí vận hành và chi phí tín dụng. Không có nhà máy; "công suất" là vốn chủ, hạn mức tăng trưởng tín dụng và năng lực huy động |
| Chuỗi giá trị | Khách hàng gửi tiền và giao dịch → huy động (CASA, tiền gửi có kỳ hạn, giấy tờ có giá) → kho bạc phân bổ → tín dụng bán lẻ/doanh nghiệp, trái phiếu, liên ngân hàng → thu nhập lãi, phí, bảo hiểm, ngoại hối → dự phòng và chi phí vốn là hai van rò rỉ |
| Nguồn doanh thu | Thu nhập lãi thuần theo phân khúc, phí dịch vụ và thẻ, bancassurance, kinh doanh ngoại hối và chứng khoán. Tách thu nhập lặp lại khỏi thu nhập một lần |
| Nhóm chi phí | Chi phí vốn (lãi suất huy động bình quân), chi phí vận hành và công nghệ, chi phí dự phòng rủi ro tín dụng, chi phí vốn chủ cho tăng trưởng |
| Chỉ tiêu vận hành | Tăng trưởng tín dụng và cơ cấu theo phân khúc, CASA, NIM và hai thành phần của nó, tỷ lệ nợ xấu và nợ nhóm 2, nợ xấu hình thành, tỷ lệ bao phủ dự phòng, chi phí tín dụng, CIR, LDR, CAR, ROE và DuPont ngân hàng, thu nhập ngoài lãi trên tổng thu nhập |
| Đòn bẩy tăng trưởng | Hạn mức tín dụng và khả năng dùng hết, CASA từ hệ sinh thái giao dịch, dịch chuyển cơ cấu sang bán lẻ, phí và bảo hiểm, giải phóng dự phòng khi chất lượng tài sản cải thiện, tăng vốn mở trần tăng trưởng |
| Rủi ro đặc thù | Chất lượng tài sản theo chu kỳ bất động sản và trái phiếu doanh nghiệp, tập trung khách hàng lớn, chi phí vốn tăng khi thanh khoản hệ thống căng, quy định về vốn và phân loại nợ, pha loãng khi tăng vốn |
| Phương pháp định giá | P/B so với ROE bền vững (scatter peer và dải lịch sử), mô hình lợi nhuận thặng dư/thu nhập còn lại, DDM khi cổ tức ổn định. Không DCF dòng tiền doanh nghiệp, không EV/EBITDA |
| Hệ hình ảnh | Không gian giao dịch, kiến trúc đô thị, khách hàng và điểm chạm số, trung tâm dữ liệu, conceptual financial về dòng vốn. Rất ít ảnh, nhiều bảng sạch. Tuyệt đối không ảnh công nghiệp |
| Biểu đồ ưu tiên | Sơ đồ dòng vốn (G), NIM + chi phí vốn, tín dụng + nợ xấu, cầu nối NIM, DuPont ROE, cơ cấu tín dụng chồng, scatter P/B × ROE, dải P/B lịch sử, ma trận độ nhạy tăng trưởng tín dụng × chi phí tín dụng |

**Hướng palette:** xanh navy sâu, vàng kim nhạt, xám bạc; đỏ để dành cho nợ
xấu. **Bẫy:** tỷ lệ nợ xấu cuối kỳ đẹp lên nhờ xóa nợ, không nhờ chất lượng;
NIM tăng vì cơ cấu khác NIM tăng vì giá; CASA cuối kỳ khác CASA bình quân.

## 3. Điện

| Trường | Nội dung |
|---|---|
| Mô hình kinh doanh | Sở hữu nhà máy điện và bán sản lượng theo hợp đồng mua bán điện hoặc thị trường điện. Doanh thu là sản lượng nhân giá; lợi nhuận phụ thuộc vào việc nhà máy có được huy động không và nhiên liệu/nước có sẵn không. Tài sản dài hạn, nợ lớn, dòng tiền dự đoán được khi hợp đồng tốt |
| Chuỗi giá trị | Nhiên liệu hoặc thủy văn/gió/mặt trời → tổ máy → điện năng → lưới truyền tải → bên mua điện theo hợp đồng hoặc thị trường → doanh thu công suất và điện năng → trả nợ, bảo dưỡng lớn, cổ tức |
| Nguồn doanh thu | Bán điện theo hợp đồng (giá công suất + giá điện năng), bán trên thị trường, chênh lệch tỷ giá được thanh toán nếu hợp đồng cho phép, dịch vụ vận hành sửa chữa nếu có |
| Nhóm chi phí | Nhiên liệu (nhiệt điện), khấu hao, lãi vay và chênh lệch tỷ giá, vận hành bảo dưỡng, bảo dưỡng lớn theo chu kỳ, phí tài nguyên nước và dịch vụ môi trường rừng (thủy điện) |
| Chỉ tiêu vận hành | Công suất đặt và khả dụng, sản lượng, hệ số sử dụng/công suất, số giờ vận hành, giá bán điện bình quân, suất tiêu hao nhiên liệu, tỷ lệ điện tự dùng, lượng nước về và mực nước hồ, ngày dừng máy bảo dưỡng, nợ ròng/EBITDA, hệ số trả nợ |
| Đòn bẩy tăng trưởng | Dự án mới vào vận hành, hết khấu hao hoặc trả xong nợ của nhà máy cũ, đàm phán lại giá hợp đồng, mùa thủy văn thuận, mở rộng năng lượng tái tạo có giá ưu đãi |
| Rủi ro đặc thù | Thủy văn và thời tiết, giá nhiên liệu và khả năng chuyển vào giá bán, bên mua chậm thanh toán, tỷ giá trên nợ ngoại tệ, sự cố tổ máy, thay đổi cơ chế giá và thị trường điện, cắt giảm công suất tái tạo |
| Phương pháp định giá | DCF từng nhà máy cộng lại (SOTP), cổ tức chiết khấu khi dòng tiền ổn định, EV/EBITDA và EV trên MW so peer. Giá trị sau khi hết hợp đồng phải nói rõ giả định |
| Hệ hình ảnh | Đập và hồ chứa, gian máy tuabin, ống khói và bãi than, cánh đồng điện mặt trời/gió, đường dây truyền tải lúc hoàng hôn, phòng điều khiển. Bản đồ vị trí nhà máy là hình bắt buộc gần như mọi báo cáo điện |
| Biểu đồ ưu tiên | Bản đồ nhà máy + công suất, sản lượng theo tháng/mùa, hệ số sử dụng so peer, cầu nối lợi nhuận theo sản lượng–giá–nhiên liệu, lịch trả nợ và khấu hao, timeline dự án, độ nhạy thủy văn × giá điện |

**Hướng palette:** xanh dương sâu của nước và lưới điện, vàng năng lượng, xám
bê tông; nhiệt điện nghiêng về than chì và cam trầm. **Bẫy:** sản lượng thiết
kế khác sản lượng thực theo thủy văn; doanh thu chênh lệch tỷ giá không phải
doanh thu điện; năm nước tốt không phải năng lực sinh lời bền vững.

## 4. Bất động sản

| Trường | Nội dung |
|---|---|
| Mô hình kinh doanh | Tích lũy quỹ đất, hoàn thiện pháp lý, xây và bán hoặc cho thuê. Giá trị nằm ở đất và tốc độ biến đất thành tiền; lợi nhuận kế toán đến theo đợt bàn giao nên rất lumpy và thường nói dối về sức khỏe hiện tại |
| Chuỗi giá trị | Quỹ đất → pháp lý và tiền sử dụng đất → quy hoạch, thiết kế → xây dựng → mở bán/presales → thu tiền theo tiến độ → bàn giao và ghi nhận → vận hành, cho thuê, phí quản lý |
| Nguồn doanh thu | Bán nhà/đất khi bàn giao, cho thuê thương mại và khu công nghiệp, phí quản lý, chuyển nhượng dự án hoặc cổ phần. Tách presales, tiền thu và doanh thu ghi nhận thành ba dòng riêng |
| Nhóm chi phí | Tiền đất và tiền sử dụng đất, xây dựng, hạ tầng, lãi vay vốn hóa, bán hàng và hoa hồng, chi phí pháp lý kéo dài |
| Chỉ tiêu vận hành | Quỹ đất theo vị trí và trạng thái pháp lý, diện tích sàn thương phẩm, presales theo dự án và giá bán bình quân, tỷ lệ hấp thụ, tiến độ xây dựng và bàn giao, backlog chưa ghi nhận, tiền thu từ khách hàng, nợ ròng và lịch đáo hạn, diện tích cho thuê và tỷ lệ lấp đầy |
| Đòn bẩy tăng trưởng | Dự án tháo gỡ pháp lý, mở bán phân khu mới, giá bán tăng theo hạ tầng quanh dự án, mảng cho thuê tạo dòng tiền đều, M&A quỹ đất sạch |
| Rủi ro đặc thù | Pháp lý và tiền sử dụng đất, thanh khoản và đáo hạn trái phiếu, lãi suất vay mua nhà, hấp thụ chậm ở phân khúc giá cao, đội chi phí xây dựng, tập trung vào một dự án gánh cả dự phóng |
| Phương pháp định giá | RNAV từng dự án trừ nợ ròng, cộng giá trị mảng cho thuê theo tỷ suất vốn hóa; P/B làm mốc kiểm chứng. DCF toàn doanh nghiệp chỉ khi lịch dự án đủ chắc. Nói rõ chiết khấu RNAV và lý do |
| Hệ hình ảnh | Ảnh dự án và vị trí là nhân vật chính: flycam khu đất, phối cảnh (ghi rõ là phối cảnh), tiến độ thi công thật, bản đồ vị trí với hạ tầng quanh dự án, không gian sống. Phối cảnh không bao giờ đặt cạnh tiến độ như thể đã xây xong |
| Biểu đồ ưu tiên | Bản đồ quỹ đất/dự án, phễu pháp lý → mở bán → bàn giao, presales + bàn giao, timeline từng dự án lớn, cầu nối RNAV, lịch đáo hạn nợ, độ nhạy giá bán × tốc độ hấp thụ |

**Hướng palette:** đất nung và be, xanh quy hoạch, đường nét bản đồ. **Bẫy:**
presales khác doanh thu; quỹ đất tổng khác quỹ đất đã đủ pháp lý để bán; lợi
nhuận năm bàn giao lớn không nhân bội số được.

## 5. Lọc dầu và năng lượng

| Trường | Nội dung |
|---|---|
| Mô hình kinh doanh | Mua dầu thô, chế biến thành sản phẩm, ăn chênh lệch crack spread trừ chi phí vận hành. Lợi nhuận báo cáo còn bị lãi/lỗ tồn kho và chênh lệch tỷ giá kéo đi rất xa khỏi lợi nhuận cốt lõi, nên tách ba lớp này là việc đầu tiên của mọi báo cáo lọc dầu |
| Chuỗi giá trị | Dầu thô nhập khẩu/nội địa → kho chứa → chưng cất và chuyển hóa (RFCC, reforming) → xăng, dầu diesel, nhiên liệu bay, LPG, hóa dầu → kho cảng, phân phối sỉ → khách hàng đầu mối và xuất khẩu. Kỳ bảo dưỡng tổng thể là một phần của chu trình, không phải sự cố |
| Nguồn doanh thu | Sản phẩm xăng dầu theo cơ cấu sản lượng, hóa dầu, xuất khẩu, dịch vụ kho cảng. Doanh thu gần như không nói gì về lợi nhuận; crack spread trên thùng mới nói |
| Nhóm chi phí | Dầu thô (áp đảo), năng lượng tự dùng, hóa chất và xúc tác, bảo dưỡng và bảo dưỡng tổng thể, khấu hao, lãi vay vốn lưu động, chênh lệch tỷ giá |
| Chỉ tiêu vận hành | Công suất chế biến và hệ số sử dụng, sản lượng chế biến, crack spread thực hiện so với crack spread tham chiếu khu vực, cơ cấu sản phẩm và tỷ lệ sản phẩm giá trị cao, ngày tồn kho và lãi/lỗ tồn kho tách riêng, ngày dừng máy, vốn lưu động trên doanh thu, nợ ròng |
| Đòn bẩy tăng trưởng | Dự án nâng cấp/mở rộng nâng công suất và chất lượng sản phẩm, đa dạng hóa dầu thô rẻ hơn, tối ưu cơ cấu sản phẩm theo crack từng loại, hóa dầu xuống hạ nguồn, chu kỳ crack spread khu vực |
| Rủi ro đặc thù | Crack spread thu hẹp, giá dầu rơi nhanh gây lỗ tồn kho, tỷ giá trên khoản vay nhập khẩu, sự cố và kéo dài bảo dưỡng, chính sách giá xăng dầu và thuế nhập khẩu, dự án nâng cấp chậm, vốn lưu động phình khi giá dầu tăng |
| Phương pháp định giá | Kịch bản theo crack spread giữa chu kỳ × sản lượng, EV/EBITDA giữa chu kỳ so peer lọc dầu khu vực, DCF có độ nhạy crack spread × hệ số sử dụng, P/B làm sàn. Không bao giờ nhân bội số với lợi nhuận một năm crack đỉnh hoặc đáy |
| Hệ hình ảnh | Câu hỏi phải trả lời cho từng doanh nghiệp, không phải bộ ảnh có sẵn: dầu thô vào bằng gì (phao SPM, cầu cảng, ống dẫn đất liền)? Sản phẩm ra bằng gì và ai sở hữu cảng đó? Bể chứa nằm đâu, cách khu công nghệ bao xa? Dự án đang ở trạng thái vật chất nào? Chỉ vẽ hạng mục đã kiểm chứng bằng công bố doanh nghiệp/nhà nước, kèm cơ chế thật — cầu dẫn ống có cần xuất không có cẩu bốc hàng, kho ngầm không phải bồn trên mặt đất, mặt bằng san lấp không phải công trường đang dựng tháp. Ánh sáng công nghiệp ấm trên nền xanh thép |
| Biểu đồ ưu tiên | Sơ đồ quy trình chế biến (G), crack spread theo thời gian có dải giữa chu kỳ, cầu nối lợi nhuận cốt lõi với tồn kho và tỷ giá, sản lượng + hệ số sử dụng, lịch bảo dưỡng, heatmap crack spread × sản lượng, kịch bản giá dầu |

**Hướng palette:** than chì và xanh dương công nghiệp, cam lò trầm làm màu nhấn,
xám thép. **Bẫy:** lợi nhuận báo cáo khác lợi nhuận cốt lõi; doanh thu tăng vì
giá dầu không phải tăng trưởng; crack spread tham chiếu khác crack spread nhà
máy thực hiện được.

## 6. Chứng khoán

| Trường | Nội dung |
|---|---|
| Mô hình kinh doanh | Bốn cỗ máy chạy trên cùng một chu kỳ thị trường: môi giới ăn phí trên thanh khoản, cho vay ký quỹ ăn chênh lệch lãi, tự doanh ăn biến động danh mục, tư vấn/bảo lãnh ăn phí theo thương vụ. Lợi nhuận có tính chu kỳ cao và đòn bẩy vận hành lớn |
| Chuỗi giá trị | Khách hàng và tài khoản → giao dịch (môi giới) → dư nợ ký quỹ và ứng trước → nguồn vốn (vốn chủ, trái phiếu, vay ngân hàng) → tự doanh trái phiếu/cổ phiếu, bảo lãnh phát hành → phí, lãi, lãi tự doanh |
| Nguồn doanh thu | Phí môi giới, lãi cho vay ký quỹ, lãi tự doanh đã và chưa thực hiện (tách riêng), phí tư vấn bảo lãnh, lưu ký và quản lý tài sản |
| Nhóm chi phí | Chi phí vốn cho sổ ký quỹ, hoa hồng môi giới, công nghệ và nhân sự, dự phòng tự doanh và phải thu khó đòi |
| Chỉ tiêu vận hành | Thị phần môi giới, giá trị giao dịch bình quân toàn thị trường, phí môi giới bình quân, dư nợ ký quỹ và tỷ lệ trên vốn chủ, lãi suất cho vay bình quân, cơ cấu tự doanh và tỷ trọng trái phiếu, ROE, tỷ lệ an toàn tài chính, số tài khoản hoạt động |
| Đòn bẩy tăng trưởng | Thanh khoản thị trường và nâng hạng, tăng vốn mở trần ký quỹ, giành thị phần bằng công nghệ và phí, bảo lãnh phát hành khi thị trường sơ cấp mở, quản lý tài sản tạo phí đều |
| Rủi ro đặc thù | Thanh khoản thị trường sụp, tự doanh lỗ khi chỉ số rơi, nợ ký quỹ tập trung vào ít mã, chi phí vốn tăng, cạnh tranh phí về không, pha loãng sau tăng vốn lớn |
| Phương pháp định giá | P/B so với ROE giữa chu kỳ, SOTP cho sổ ký quỹ và tự doanh, EPS giữa chu kỳ × P/E làm mốc. Kịch bản theo thanh khoản thị trường là bắt buộc; một con số định giá duy nhất cho công ty chứng khoán gần như luôn là giả vờ chính xác |
| Hệ hình ảnh | Sàn giao dịch và màn hình dữ liệu (không số đọc được), kiến trúc tài chính đô thị, khách hàng số, conceptual financial. Bảng và đường là nhân vật chính; ảnh chỉ ở bìa và phân chương |
| Biểu đồ ưu tiên | Thanh khoản thị trường + thị phần, cầu nối lợi nhuận theo bốn mảng, dư nợ ký quỹ + chi phí vốn, cơ cấu tự doanh, ROE qua chu kỳ, scatter P/B × ROE, kịch bản theo giá trị giao dịch bình quân |

**Hướng palette:** navy hoặc than chì, một màu nhấn điện duy nhất, xám bạc.
**Bẫy:** lãi tự doanh chưa thực hiện khác tiền; thị phần một quý khác vị thế;
ROE năm thị trường nóng không phải ROE bền vững.

---

## Mẫu trống cho ngành khác

```markdown
# Sector Profile — [ngành] / [doanh nghiệp]

1. Mô hình kinh doanh: tiền sinh ra ở đâu, biến số nào làm lợi nhuận đổi nhất?
2. Chuỗi giá trị: đầu vào → ... → khách hàng, khâu nào giữ biên?
3. Nguồn doanh thu: tách theo sản lượng × giá, hay dư nợ × lãi suất, hay...?
4. Nhóm chi phí: nhóm nào lớn nhất, nhóm nào biến động nhất, cố định hay biến đổi?
5. Chỉ tiêu vận hành: 8-12 KPI đặc trưng, kèm mẫu số và bẫy đọc nhầm của từng KPI
6. Đòn bẩy tăng trưởng: cái gì thật sự đẩy lợi nhuận trong 3 năm tới?
7. Rủi ro đặc thù: rủi ro của ngành này, không phải rủi ro chung chung
8. Phương pháp định giá: phương pháp chính, mốc kiểm chứng, phương pháp cấm dùng
9. Hệ hình ảnh: asset nào giải thích được tài chính, asset nào cấm vì sai ngành?
10. Biểu đồ ưu tiên: hình cho từng câu hỏi lớn của ngành
Hướng palette:
Bẫy số liệu của ngành:
Dữ liệu chưa có và nguồn sẽ lấy:
```

Điền xong mới sang Slide Plan: mỗi đòn bẩy tăng trưởng và mỗi rủi ro đặc thù
thường thành một trang, mỗi KPI chính xuất hiện ít nhất một lần dưới dạng hình,
và trang G dựng thẳng từ trường 2.


Cảnh báo chung cho mọi ngành ở trên: danh sách hình ảnh của một Sector Profile là câu hỏi cần kiểm chứng cho doanh nghiệp đang làm, không phải danh sách hạng mục để gán cho nó. Mẫu tham khảo cho cách tư duy; hạng mục phải đúng thực tế doanh nghiệp, có nguồn ghi lại.
