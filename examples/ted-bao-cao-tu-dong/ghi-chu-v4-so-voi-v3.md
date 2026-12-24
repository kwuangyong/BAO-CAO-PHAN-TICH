# TED v4 so với v3 — ràng buộc mới trên repo (879c01b + 86444a4)

Ngày dựng: 23/12/2026. Số liệu/luận điểm giữ nguyên v3, kể cả Dự báo ASEANSC tự xây vì thị trường chưa có dự báo công khai về TED nên không có trung vị; không trích dẫn tổ chức bên ngoài.

## Cái mới áp dụng
- Cấu trúc năm phần tiếng Việt: Phần I Câu hỏi đầu tư (03–05), Phần II Cỗ máy tài sản (06–16), Phần III Điểm nghẽn tài chính (17–24), Phần IV Tranh luận định giá (25–31), Phần V Quyết định đầu tư (32–40), Phụ lục (41–44). Header mọi trang ghi phần; nhãn phụ Tóm tắt đầu tư, Nhận định khác biệt, Định giá đảo ngược, Danh mục kiểm chứng.
- Bỏ toàn bộ dòng nguồn chân trang và dòng bản tự động trên mặt báo cáo kể cả bìa/mục lục/phụ lục; truy vết giữ ở ghi-chu-nguon-va-gioi-han-v4.md và file nghiên cứu nội bộ.
- Ảnh AI: mô tả ảnh một dòng riêng, ghi chú minh họa AI dòng dưới bằng font nghiêng thật Noto Sans Italic 26–30 canvas, nhỏ hơn rõ rệt nội dung chính F50; bìa tách ghi chú AI ở góc phải dưới.
- Sàn chữ: đoạn phân tích F50 canvas = 25 ở 1920×1080 (264 dòng ở sàn); heading trang nhỏ nhất 84 canvas = 42.0 ở 1920; heading panel và nhãn phần F64 canvas = 32 ở 1920. Ngoại lệ: chú thích ảnh AI nghiêng 26-30 canvas (13-15 ở 1920), nhãn trục/bảng/phụ đề panel 28-44 canvas được nhỏ hơn sàn; sàn áp cho đoạn phân tích chính và heading trang/panel.
- Trang mới 05 Driver–KPI–Proxy Map: sáu driver (phần việc liên danh, nghiệm thu, biên/thầu phụ, thiểu số, phải thu, Red One) gắn KPI đo được và proxy khi thiếu số gốc, kèm hai đồ thị neo.
- Trang mới 30 Catalyst-to-Valuation Bridge: catalyst dịch thành EPS và đồng/cp ở thước P/E cơ sở 8,0 lần (rail +300 tỷ ≈ +12.560 đ/cp, biên +1đ% ≈ +11.200, thiểu số 25% ≈ −7.640, Trung Kính cơ sở −8.361), kèm độ nhạy EPS và SOTP.
- Danh mục kiểm chứng (trang 40) tường minh ngưỡng bác bỏ: doanh thu 2027 dưới 2.100 tỷ, thiểu số trên 25% hai quý liên tiếp, phải thu + dở dang tăng nhanh hơn doanh thu, phần việc TV-02/metro thấp hơn khoảng ƯT, Red One không công bố gia hạn/thoái.
- Mục lục institutional cập nhật năm phần + phụ lục, cột thông tin cổ phiếu và kịch bản giữ nguyên.

## Trang đổi vị trí
- Cổ đông/thanh khoản, khả năng đầu tư, cổ đông chiến lược, quản trị, tuân thủ, cổ tức và rủi ro chuyển từ chương VI/VII cũ vào Phần V Quyết định đầu tư (32–40).
- Dự báo ASEANSC chuyển vào Phần IV Tranh luận định giá (trang 31); phụ lục lùi xuống 41–44. Tổng 42 → 44 trang.

## Đánh đổi khi tăng chữ
- Đoạn phân tích F40 → F50 canvas và heading panel F40 → F64 làm vùng đồ thị thấp hơn khoảng 8–12% chiều cao; một số trang biểu đồ sát đáy hơn nhưng vẫn trên vùng Dễ đọc nhầm, QA 0 lỗi chặn.
- Chữ phụ trong sơ đồ (workflow, org chart, timeline, bảng phụ lục) giữ 28–44 canvas như ngoại lệ nhãn sơ đồ/bảng đã ghi trong QA, để không phải cắt nội dung; nếu áp sàn 25 cho mọi nhãn, deck phải tăng thêm khoảng 6–8 trang.
- Bỏ chân nguồn làm trang thoáng hơn nhưng người đọc trên mặt báo cáo không còn thấy nguồn từng trang; bù bằng trang 44 giới hạn/công bố và ghi chú nội bộ truy vết đầy đủ.

QA: 44 trang; chi tiết qa-report-v4.md. Không đẩy GitHub.
