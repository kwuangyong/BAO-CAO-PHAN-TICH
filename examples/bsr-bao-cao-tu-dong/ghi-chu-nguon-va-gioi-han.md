# BSR — Ghi chú nguồn và giới hạn

Công ty cổ phần - Tổng Công ty Lọc hóa dầu Việt Nam (HOSE: BSR). Thu thập lúc 2026-12-21T11:14:59+07:00; giá cuối 2026-12-18. File này do `run.py` rút tự động từ `data.json`, `research.json` và `analysis.json` sau mỗi lần chạy, nên nó luôn khớp với bản báo cáo và mô hình cùng đợt chạy.

**Trạng thái bản này:** đã trộn báo cáo phân tích công ty chứng khoán và đối chiếu BCTC gốc khi có file (xem mục hai lớp nguồn ở cuối). Không có khuyến nghị mua/bán của pipeline và không có giá mục tiêu duy nhất; giá mục tiêu trên trang thị trường kỳ vọng là của từng CTCK.

## Tên doanh nghiệp

Tên chính trên báo cáo là **Công ty cổ phần - Tổng Công ty Lọc hóa dầu Việt Nam**, lấy từ nghiên cứu có nguồn chứ không lấy nguyên văn API hồ sơ (API ghi: “Công ty Cổ phần - Tổng Công ty Lọc Hoá dầu Việt Nam”). ĐHĐCĐ thường niên 13/4/2026 thông qua đổi tên; BSR công bố chính thức hoạt động dưới tên mới từ 10/5/2026, thay tên CTCP Lọc hóa dầu Bình Sơn. Báo cáo dùng tên cũ 'Lọc hóa dầu Bình Sơn' là đã cũ. Nguồn: BSR (bsr.com.vn, trang tin chính thức). https://bsr.com.vn/web/bsr-eng/new-events?p_p_id=com_liferay_asset_publisher_web_portlet_AssetPublisherPortlet_INSTANCE_hxls&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_com_liferay_asset_publisher_web_portlet_AssetPublisherPortlet_INSTANCE_hxls_cur=4&_com_liferay_asset_publisher_web_portlet_AssetPublisherPortlet_INSTANCE_hxls_delta=7&p_r_p_resetCur=false&_com_liferay_asset_publisher_web_portlet_AssetPublisherPortlet_INSTANCE_hxls_cur=13

## Nguồn số liệu tự động

- **VNDIRECT dchart VN-Index** — VN-Index 2017-08-24..2026-12-18, lịch phiên chuẩn (thu thập 2026-12-21T11:14:59+07:00)  
  https://dchart-api.vndirect.com.vn/dchart/history?symbol=VNINDEX&resolution=D&from=1262304000&to=1797826499
- **Yahoo Finance chart API** — OHLCV + adj_close + cổ tức/chia tách, giá VND (thu thập 2026-12-21T11:14:59+07:00)  
  https://query1.finance.yahoo.com/v8/finance/chart/BSR.VN?period1=1262304000&period2=1797826499&interval=1d&events=div%2Csplit
- **VNDIRECT dchart** — OHLCV chưa điều chỉnh (dự phòng + giai đoạn trước HOSE) (thu thập 2026-12-21T11:14:59+07:00)  
  https://dchart-api.vndirect.com.vn/dchart/history?symbol=BSR&resolution=D&from=1262304000&to=1797826499
- **Vietcap IQ hồ sơ công ty** — tên, ngành ICB, mô tả, ngày niêm yết, số cổ phiếu, free float (thu thập 2026-12-21T11:14:59+07:00)  
  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/BSR
- **CafeF CompanyIntro** — website, giới thiệu ngắn (thu thập 2026-12-21T11:14:59+07:00)  
  https://cafef.vn/du-lieu/Ajax/PageNew/CompanyIntro.ashx?Symbol=bsr
- **Vietcap IQ cổ đông** — cổ đông lớn/lãnh đạo; pct theo ngày công bố từng dòng, có thể lệch số CP hiện tại (thu thập 2026-12-21T11:14:59+07:00)  
  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/BSR/shareholder
- **Vietcap IQ BCTC INCOME_STATEMENT** — income: 8 kỳ năm + 33 quý (quý là quý đơn, không lũy kế — đã kiểm tra cfa1 khớp KQKD quý) (thu thập 2026-12-21T11:14:59+07:00)  
  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/BSR/financial-statement?section=INCOME_STATEMENT
- **Vietcap IQ BCTC BALANCE_SHEET** — balance: 8 kỳ năm + 34 quý (quý là quý đơn, không lũy kế — đã kiểm tra cfa1 khớp KQKD quý) (thu thập 2026-12-21T11:14:59+07:00)  
  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/BSR/financial-statement?section=BALANCE_SHEET
- **Vietcap IQ BCTC CASH_FLOW** — cashflow: 8 kỳ năm + 33 quý (quý là quý đơn, không lũy kế — đã kiểm tra cfa1 khớp KQKD quý) (thu thập 2026-12-21T11:14:59+07:00)  
  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/BSR/financial-statement?section=CASH_FLOW
- **CafeF BCTC tóm tắt KQKD** — income năm, trường có nhãn tiếng Việt (đối chiếu + kỳ cũ) (thu thập 2026-12-21T11:14:59+07:00)  
  https://apiweb.cafef.vn/api/v1/BCTC/GetReportSummary?symbol=BSR&pageIndex=1&pageSize=30&reportType=KQKD&TypeTime=1
- **CafeF BCTC tóm tắt CDKT** — balance năm, trường có nhãn tiếng Việt (đối chiếu + kỳ cũ) (thu thập 2026-12-21T11:14:59+07:00)  
  https://apiweb.cafef.vn/api/v1/BCTC/GetReportSummary?symbol=BSR&pageIndex=1&pageSize=30&reportType=CDKT&TypeTime=1
- **CafeF cùng ngành** — mã cùng phân ngành CafeF (rộng, cần lọc tay theo chuỗi giá trị) (thu thập 2026-12-21T11:14:59+07:00)  
  https://cafef.vn/du-lieu/Ajax/CungNganh/AjaxSameCategory.ashx?symbol=bsr&pageIndex=1

## Đối chiếu chéo và chênh lệch chưa chốt

Pipeline giữ một nguồn và ghi lại chỗ lệch, không lặng lẽ chọn thay người phân tích. Các dòng dưới đây cần đối chiếu BCTC gốc trước khi trích số của kỳ liên quan.

- **income.revenue 2018**: Vietcap IQ 111,952.3 so CafeF 56,058.8 tỷ đồng, lệch 99.7% — lệch >0,1% — giữ Vietcap, rà BCTC gốc
- **income.cogs 2018**: Vietcap IQ 106,914.0 so CafeF 55,111.3 tỷ đồng, lệch 94.0% — lệch >0,1% — giữ Vietcap, rà BCTC gốc
- **income.gross_profit 2018**: Vietcap IQ 5,038.2 so CafeF 947.6 tỷ đồng, lệch 431.7% — lệch >0,1% — giữ Vietcap, rà BCTC gốc
- **income.operating_profit 2018**: Vietcap IQ 3,771.2 so CafeF 245.4 tỷ đồng, lệch 1,437.0% — lệch >0,1% — giữ Vietcap, rà BCTC gốc
- **income.profit_before_tax 2018**: Vietcap IQ 3,786.3 so CafeF 253.4 tỷ đồng, lệch 1,394.0% — lệch >0,1% — giữ Vietcap, rà BCTC gốc
- **income.net_profit 2018**: Vietcap IQ 3,556.9 so CafeF 226.1 tỷ đồng, lệch 1,472.9% — lệch >0,1% — giữ Vietcap, rà BCTC gốc
- **BCTC năm Vietcap vs CafeF (trường trùng)** — chỉ liệt kê riêng các trường lệch >0,1% ở trên; không có dòng lệch nghĩa là khớp

## Khoảng trống dữ liệu (lớp thu thập báo)

- Giá trước 2025-01-06 lấy VNDIRECT chưa điều chỉnh (adj_close=null, thường là giai đoạn UPCOM/HNX); điểm nối với Yahoo có thể gãy do điều chỉnh cổ tức/chia tách
- Công ty con/liên kết và lịch sử hình thành: Vietcap/CafeF không có endpoint công khai (đã thử subsidiary/affiliate/officer/event -> 404) — cần BCTN/công bố, lớp nghiên cứu bổ sung
- Công bố/sự kiện gần đây: không có API công khai sống (VNDIRECT finfo đóng kết nối, CafeF Events 404, HOSE là SPA) — lớp nghiên cứu lấy từ công bố gốc
- Dòng tiền vay gross của API (cfa29/cfa30) không dùng được: quý suy diễn từ lũy kế ra số âm vô nghĩa, nên pipeline không ánh xạ; dư nợ lấy từ bảng cân đối (bsa56/bsa71, đã xác nhận bằng BCTC gốc BSR và kiểm tra chéo FPT), dòng tiền vay ròng cần BCTC gốc khi thật sự cần
- CafeF cùng ngành không trả mã nào khác (ngành hẹp/độc quyền niêm yết) — peers phải chọn tay, lưu ý đối thủ lớn chưa niêm yết sẽ không xuất hiện

## Nghiên cứu có nguồn riêng cho mã này

File nghiên cứu có nguồn (tại 2026-12-21). Mỗi mục có ngày của thông tin (date), tên nguồn (source) và URL. Mục ghi 'chưa kiểm chứng' nghĩa là chưa tìm được công bố chính thức đủ tin cậy trong đợt tra cứu này, không suy đoán thay nguồn. Ước tính/dự báo của công ty chứng khoán được ghi riêng, không trình bày như công bố chính thức của BSR/PVN.

### Cảnh báo tiến độ dự án — không được trình bày như chắc chắn

Thông cáo BSR 09/7/2026 ghi đồng thời hai mốc không khớp nhau: triển khai 37 tháng kể từ ngày hợp đồng EPC có hiệu lực VÀ đưa vào vận hành trong năm 2028. 37 tháng từ giữa 2026 rơi vào khoảng 08/2029, nên 'vận hành 2028' chỉ khớp nếu ngày hiệu lực hợp đồng sớm hơn ngày ký hoặc mốc 2028 là vận hành từng phần. Pipeline không được chọn một mốc rồi trình bày như chắc chắn; phải ghi cả hai kèm ghi chú chưa rõ, hoặc chỉ ghi '37 tháng từ ngày EPC có hiệu lực theo kế hoạch công bố'.  
Nguồn: BSR (bsr.com.vn) (2026-07-09). https://www.bsr.com.vn/vi/web/bsr-eng/w/a-milestone-ushering-in-a-new-development-phase-for-vietnams-energy-and-refining-petrochemical-industry

### Chưa kiểm chứng được

- Chi phí bảo dưỡng tổng thể TA5 và TA6: chưa kiểm chứng. BSR không công bố con số chi phí trong các nguồn đã tra; số khoảng 1.500 tỷ đồng cho TA6 là ước tính của bên phân tích chứng khoán.
- GRM (biên lọc dầu gộp) riêng của BSR: chưa kiểm chứng, không có chuỗi GRM do BSR công bố; chỉ có crack spread thực tế 9 tháng 2026 qua tường thuật gặp gỡ nhà đầu tư.
- Mốc vận hành dự án nâng cấp mở rộng: thông cáo BSR ghi cả '37 tháng từ ngày EPC có hiệu lực' lẫn 'vận hành trong năm 2028', hai mốc không khớp nhau nếu tính từ 07/2026. Cần văn bản gốc về ngày hiệu lực hợp đồng EPC để chốt.
- Ngày Thủ tướng phê duyệt tổng mức đầu tư 36.397 tỷ đồng (một nguồn ghi 02/12/2025): chưa kiểm chứng bằng văn bản gốc.
- Sản lượng và kết quả thực tế cả năm 2026: chưa có tại 21/12/2026; chỉ có số sơ bộ 9 tháng qua tường thuật Vietcap.
- Cơ cấu sản phẩm cả năm 2025/2026 theo tấn: chưa tìm được bảng đầy đủ từ BSR; bảng gần nhất dùng được là quý I/2025. Trang giới thiệu NMLD trên bsr.com.vn chứa số thiết kế cũ (192.000 thùng/ngày, RON 92 lớn hơn RON 95) — không dùng.
- Tỷ trọng dầu thô nhập khẩu 2026 khoảng 15%: một nguồn duy nhất (PetroTimes), giảm mạnh so với 31% năm 2025; cần đối chiếu thêm trước khi vẽ thành xu hướng.
- Tái khởi động nhà máy Bio-Ethanol Dung Quất (BSR-BF) từ 01/2026: chỉ có trong báo cáo PSI, chưa kiểm chứng bằng công bố BSR; trạng thái pháp lý phá sản hiện tại của BSR-BF cũng chưa rõ.
- Tháng cụ thể của TA6 năm 2027 và lịch bảo dưỡng Nghi Sơn 08/2027 (Reuters dẫn lại): chưa kiểm chứng bằng công bố chính thức của BSR/NSRP.
- Cổ tức năm 2020 (64 đồng/cp) và các năm 2021-2022 lấy từ tổng hợp CafeF/Stockbiz, chưa đối chiếu nghị quyết gốc từng năm.

### Dễ cũ nhất — kiểm tra lại trước khi phát hành

- Tỷ lệ PVN 92,13% và free float 7,87%: dễ cũ nhất, có thể đổi trước 11/3/2027 do thời hạn khắc phục điều kiện công ty đại chúng.
- Tiến độ dự án nâng cấp mở rộng: mốc mới nhất 30/11/2026 (bàn giao mặt bằng); thi công EPC, thu xếp tín dụng 2027 và TA6 sẽ làm số này cũ theo quý.
- Crack spread: số 9 tháng 2026 và dự báo 2027 của ban lãnh đạo sẽ cũ ngay khi có BCTC quý IV/2026; không dùng lại sau quý I/2027 mà không cập nhật.
- Kế hoạch kinh doanh 2026 (LNST 2.162 tỷ đồng) đã bị thực tế 9 tháng vượt hơn 10 lần — chỉ dùng để minh họa mức thận trọng của kế hoạch, không dùng làm kỳ vọng.
- Tên công ty: mọi tài liệu trước 10/5/2026 dùng 'Lọc hóa dầu Bình Sơn'; báo cáo mới phải dùng 'Tổng Công ty Lọc hóa dầu Việt Nam' và ghi tên cũ khi dẫn nguồn cũ.
- Số cổ phiếu/EPS/BVPS trước 29/10/2025 phải điều chỉnh hệ số 1,615 (phát hành 61,5%) trước khi so với hiện tại; vốn điều lệ 31.005 tỷ đồng trong tài liệu cũ đã lỗi thời.

## Giới hạn của mô hình

- Trường thiếu một phần: LNST thuộc cổ đông công ty mẹ (thiếu 2/10 năm); Khấu hao (thiếu 2/10 năm); Chi phí lãi vay (thiếu 2/10 năm); EPS công bố (thiếu 3/10 năm); Vay ngắn hạn (thiếu 2/10 năm); Vay dài hạn (thiếu 2/10 năm); Phải trả người bán (thiếu 2/10 năm); Lợi ích cổ đông không kiểm soát (thiếu 2/10 năm); Dòng tiền hoạt động (CFO) (thiếu 2/10 năm); Dòng tiền đầu tư (CFI) (thiếu 2/10 năm); Dòng tiền tài chính (CFF) (thiếu 2/10 năm); Capex (chi mua TSCĐ) (thiếu 2/10 năm). Trung vị lịch sử chỉ dùng năm có dữ liệu.
- DOANH NGHIỆP CHU KỲ (nhận diện từ độ biến động biên: biên gộp năm dao động 15,0 điểm % giữa năm thấp nhất và cao nhất; độ lệch chuẩn biên gộp năm 4,5 điểm %; biên ròng năm dao động 13,7 điểm %; biên gộp quý dao động 25,3 điểm % trong tối đa 16 quý gần nhất; LNST năm đã đổi dấu trong giai đoạn quan sát). Biên dự phóng neo trung vị chu kỳ chứ không ngoại suy năm gần nhất, và kịch bản chạy theo phân vị biên đã xảy ra. Mô hình không dự báo được crack spread/GRM, giá hàng hóa hay lãi/lỗ tồn kho; nó chỉ dịch giả định biên thành giá trị. Đừng trích kịch bản cơ sở như một dự báo cho năm tới.
- WACC dùng thành phần mặc định (phi rủi ro 4%, beta 1,0, ERP 7,5%, chi phí nợ 8%), không phải số quan sát thị trường lúc chạy. Người phân tích cần chỉnh ở sheet Giả định.
- Dự phóng cơ học không biết dự án, bảo dưỡng lớn, hợp đồng hay thay đổi công suất cụ thể nào. Nếu có sự kiện như vậy trong dữ liệu định tính, người phân tích phải tự đưa vào giả định.
- Năm 2026 đã có 3 quý công bố (doanh thu 164.216 tỷ đồng, LNST mẹ 24.899 tỷ đồng), nên dự phóng bắt đầu từ 2027 chứ không dựng lại 2026 từ 2025. Doanh thu năm dự phóng đầu tiên được lũy kế tăng trưởng cơ học qua các năm ở giữa, tức là mức chuẩn hóa chứ không nối tiếp mặt bằng giá của năm dở dang; phần quý còn lại của năm dở dang không nằm trong DCF, trong khi tiền ròng và vốn chủ lấy ở bảng cân đối gần nhất nên đã chứa kết quả các quý đã công bố.
- TIỀN MẶT BỊ GIỚI HẠN: Khoản 2.735,630 tỷ đồng tại Ngân hàng Việt Nam Hiện Đại đang tạm dừng giao dịch; ban điều hành cho rằng sẽ giao dịch lại khi có quy định cụ thể của Ngân hàng Nhà nước. Mô hình tách khoản này khỏi tiền mặt tự do khi định giá — tiền chưa rút được thì không cộng vào giá trị cổ đông như tiền mặt. (Nguồn: Thuyết minh BCTC hợp nhất Q3/2026.) Nợ ròng trong định giá đã cộng ngược khoản này; tỷ lệ lịch sử giữ số sổ sách.
- KỲ BẤT THƯỜNG 2018: 2018 không phải một kỳ kế toán pháp lý duy nhất: kỳ chính 01/07–31/12/2018 sau cổ phần hóa cộng cột so sánh 01/01–30/06/2018 của công ty TNHH MTV. Vietcap cộng cả hai nửa (doanh thu 111.952 tỷ), CafeF lấy riêng nửa cuối (56.059 tỷ). Báo cáo dùng số cả năm khi phân tích kinh tế và ghi rõ phạm vi này.

Đơn vị xuyên suốt: báo cáo tài chính theo tỷ đồng, giá theo đồng/cổ phiếu, tỷ lệ trong `analysis.json` là thập phân (0,12 = 12%) và được render thành phần trăm. Tăng trưởng lợi nhuận qua điểm 0 (lợi nhuận đổi dấu) để trống thay vì in một số phần trăm vô nghĩa.

## Báo cáo CTCK và BCTC gốc

- **Báo cáo phân tích công ty chứng khoán (Vietstock/CafeF/Vietcap)** (`analyst_reports.json`): đã có file (analyst_reports.json) và đã trộn vào mô hình/trang báo cáo.
- **Đối chiếu báo cáo tài chính gốc** (`financial_statements_check.json`): đã có file (financial_statements_check.json) và đã trộn vào mô hình/trang báo cáo.

### Lỗi đối chiếu BCTC gốc phát hiện — data.json hoán đổi nhãn nợ vay và phải trả người bán

Nợ ròng, vốn lưu động, đòn bẩy và mọi định giá dùng nhãn hiện tại đều sai. Ví dụ Q3/2026 nợ vay thật là 13.525 tỷ chứ không phải 4 tỷ. Lớp thu thập phải sửa ánh xạ trước khi mô hình chạy lại; tôi không tự sửa collect.py vì ngoài phạm vi được giao.

Ánh xạ đã sửa ở gốc `pipeline/collect.py` (bsa56 vay ngắn hạn, bsa57 phải trả người bán, bsa167 doanh thu chưa thực hiện, bsa71 vay dài hạn), kiểm tra chéo mẫu chung trên FPT. Dòng tiền vay gross của API không còn được ánh xạ.

- **Kỳ bất thường 2018**: 2018 không phải một kỳ kế toán pháp lý duy nhất: kỳ chính 01/07–31/12/2018 sau cổ phần hóa cộng cột so sánh 01/01–30/06/2018 của công ty TNHH MTV. Vietcap cộng cả hai nửa (doanh thu 111.952 tỷ), CafeF lấy riêng nửa cuối (56.059 tỷ). Báo cáo dùng số cả năm khi phân tích kinh tế và ghi rõ phạm vi này. Nguồn: BCTC hợp nhất kiểm toán 2018 (Deloitte)
- **Điều chỉnh định giá (restricted_cash, 2735.63 tỷ đồng)**: Khoản 2.735,630 tỷ đồng tại Ngân hàng Việt Nam Hiện Đại đang tạm dừng giao dịch; ban điều hành cho rằng sẽ giao dịch lại khi có quy định cụ thể của Ngân hàng Nhà nước. Mô hình tách khoản này khỏi tiền mặt tự do khi định giá — tiền chưa rút được thì không cộng vào giá trị cổ đông như tiền mặt. Nguồn: Thuyết minh BCTC hợp nhất Q3/2026

### Báo cáo CTCK đã dùng

- **Vietcap** (2026-12-17, full_text, Vietstock): khuyến nghị của họ MUA (khuyến nghị BSR họ duy trì, cập nhật gần nhất 28/09/2026), giá mục tiêu của họ 35800. Lưu ý: Giá mục tiêu 35.800 có từ báo cáo cập nhật 28/09/2026, trước BCTC Q3; báo cáo ngành 17/12 duy trì nó nhưng không dựng lại mô hình BSR.
- **KAFI** (2026-12-09, public_summary, CafeF): khuyến nghị của họ TRUNG LẬP, giá mục tiêu của họ 25150. Lưu ý: PDF không lấy được: nút tải của CafeF nằm trong Blazor/SignalR, HTML công khai không chứa URL PDF. Không ghi dự phóng tuyệt đối vì tóm tắt công khai không có; số trên trang tổng hợp tự động khác không được dùng làm nguồn chính.
- **DSC** (2026-11-26, full_text, Vietstock; CafeF cũng đăng 28/11/2026): khuyến nghị của họ THEO DÕI, giá mục tiêu của họ 26900. Lưu ý: Phần đã trích không công bố rõ LNST/EPS 2027 nên không tự suy từ LNTT.
- **BETA** (2026-11-11, full_text, Vietstock): khuyến nghị của họ —, giá mục tiêu của họ không có số. Lưu ý: Số trích thêm 363 tỷ dự phòng trong Q3 là của BETA. BCTC gốc xác nhận dự phòng cuối Q3 677,913 tỷ và trích lập 9 tháng 546,897 tỷ; Vietcap ghi tăng 557 tỷ so với cuối Q2, nên 363 tỷ không nên dùng nếu chưa đối chiếu.
- **SHS** (2026-11-06, public_summary, CafeF (metadata) + Vietstock (bài tóm tắt 09/11/2026)): khuyến nghị của họ KHẢ QUAN, giá mục tiêu của họ 30200. Lưu ý: Chưa đọc PDF gốc từ Vietstock/CafeF; số lấy từ bài tóm tắt công khai của Vietstock, vì vậy không bổ sung EPS 2027 từ trang tổng hợp khác.
- **ACBS** (2026-11-05, full_text, Vietstock): khuyến nghị của họ MUA, giá mục tiêu của họ 34500. Lưu ý: Bảng của ACBS ghi EPS 2025 là 644 đồng, khác EPS gốc 1.040 đồng; không rõ cơ sở bình quân gia quyền.
- **Vietcap** (2026-10-30, full_text, Vietcap chính thức): khuyến nghị của họ —, giá mục tiêu của họ không có số. Lưu ý: Trang Vietcap là ứng dụng động; curl thường không thấy nội dung, cần trình duyệt/render phía client.
- **Vietcap** (2026-09-28, public_summary, CafeF; ngày gốc đối chiếu từ báo cáo ngành Vietcap 17/12/2026): khuyến nghị của họ MUA, giá mục tiêu của họ 35800. Lưu ý: Dự báo LNST cả năm 2026 đã bị thực tế 9 tháng vượt qua; dùng để hiểu phương pháp, không dùng như dự phóng hiện hành.
- **TCBS** (2026-09-28, full_text, Vietstock): khuyến nghị của họ —, giá mục tiêu của họ không có số. Lưu ý: Viết trước BCTC Q3. TCBS ghi đổi tên 09/05/2026, trong khi brief của pipeline ghi 10/5/2026; không tự hợp nhất.
- **VCBS** (Thị giá trong báo cáo ngày 01/04/2026, full_text, Vietstock): khuyến nghị của họ MUA, giá mục tiêu của họ 34533. Lưu ý: Đã cũ so với Q3; thực tế 9 tháng vượt xa cả kịch bản tích cực.

### Thấy dấu vết nhưng chưa lấy được toàn văn

- **VIX** (2026-11-26): TRUNG LẬP, giá mục tiêu 26.345 đồng/cp trong kết quả tìm kiếm/tổng hợp; chưa lấy được toàn văn từ Vietstock/CafeF/Vietcap trong đợt này
- **FPTS** (2026-11-18/19): MUA 29.300 đồng/cp trong tổng hợp tìm kiếm; chưa xác minh PDF công khai từ ba trang được giao
- **PSI** (2026-11-18): MUA 27.600 đồng/cp trong tổng hợp tìm kiếm; chưa xác minh PDF công khai
- **KIS** (2026-11): Trang mã BSR của Vietstock liệt kê KIS ngày 11/11/2026 trong danh sách báo cáo, nhưng tìm kiếm tài liệu của Vietstock timeout nên chưa lấy được ID/PDF
- **DSC (cũ)** (2025-11-23): Vietstock ID 18158, THEO DÕI 14.300 đồng/cp. Sau ngày chia cổ phiếu nên đã ở cơ sở mới; không tải vì đã có bản tháng 11/2026
