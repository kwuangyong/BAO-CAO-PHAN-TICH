# Kho 01 · Thư viện ảnh và biểu tượng

Mở index.html sau khi tải thư mục để duyệt ngoại tuyến. Trên GitHub xem [31 ảnh PNG](png) và [12 icon SVG](icons). Tất cả ảnh là minh họa AI, không phải tư liệu hiện trường. Mã là gợi ý tìm kiếm, không xác nhận quyền sở hữu. Ghi “Minh họa AI” ngoài ảnh trong báo cáo.

Từ thư mục chứa SKILL.md, dùng Python 3 không cần thư viện ngoài.

~~~sh
python3 assets/Kho-01/search.py --ticker HSG "dây chuyền tôn mạ"
python3 assets/Kho-01/search.py --ticker HSG "xuất khẩu"
python3 assets/Kho-01/search.py --ticker VSH "thủy văn" --kind icon
python3 assets/Kho-01/search.py "phụ tải" --kind image
python3 assets/Kho-01/search.py --ticker BSR --limit 10
~~~

Kết quả là JSON. Đường dẫn path tính từ thư mục skill. Chọn theo ID, đọc note và mở đúng tệp. Công cụ ưu tiên cụm từ cụ thể, số từ khóa khớp rồi đến mã. Tìm không dấu được. Khi truy vấn có chủ đề, trùng mã đơn thuần không đủ để trả kết quả. Khi chỉ nhập mã, công cụ liệt kê ứng viên gắn mã. Tìm theo từng cụm ngắn để tránh từ khóa nhiễu.

| Câu hỏi | Ảnh | Icon gợi ý |
|---|---|---|
| HSG gia công tôn như thế nào? | [ST03](png/ST03.png) | [Cuộn thép](icons/coil.svg) |
| HSG xuất khẩu trong bối cảnh nào? | [MA01](png/MA01.png) | [Container](icons/container.svg) |
| Thủy văn ảnh hưởng VSH ra sao? | [EL01](png/EL01.png) hoặc [EL03](png/EL03.png) | [Mưa](icons/rain.svg) |
| REE có trang riêng về điện gió? | [EVF-C4](png/EVF-C4.png) nếu phù hợp bối cảnh ven biển | [Tua-bin](icons/wind.svg) |

Tra tiếp bằng tên vật thể hoặc từ đồng nghĩa nếu kết quả chưa phù hợp. Không tạo ảnh chỉ vì truy vấn trống. Ví dụ phân tích NIM thường cần đồ thị, hình chi nhánh không giải thích được chênh lệch lãi suất.

Danh mục máy đọc nằm trong [data.json](data.json) và [icons.json](icons.json). Đường dẫn file trong hai danh mục tính từ thư mục này. Khi bổ sung tệp, dùng ID duy nhất, cập nhật danh mục và bản xem ngoại tuyến, rồi chạy python3 -B test_search.py tại đây.

## EVF · Tài trợ dự án điện

EVF là bên tài trợ. Không dùng hình để khẳng định EVF sở hữu công trình, cấp tín dụng cho dự án cụ thể hay đã thu nợ. Các cảnh C1–C5 chỉ là lựa chọn minh họa. Kiểm tra thuyết minh BCTC trước khi đưa vào cơ cấu dư nợ. B3 đang thi công, B4 đã vận hành. Không suy diễn đây là ảnh cùng một dự án qua các năm.

~~~sh
python3 assets/Kho-01/search.py --ticker EVF --kind image --limit 14
python3 assets/Kho-01/search.py --ticker EVF "giải ngân"
~~~

| Mã | Chủ đề | Kích thước |
|---|---|---|
| [EVF-A1](png/EVF-A1.png) | Tháp điện lúc hoàng hôn | 1672 × 941 |
| [EVF-A2](png/EVF-A2.png) | Tòa nhà tài chính phản chiếu lưới điện | 1672 × 941 |
| [EVF-A3](png/EVF-A3.png) | Mạng lưới điện ban đêm | 1672 × 941 |
| [EVF-B1](png/EVF-B1.png) | Bàn ngân quỹ | 1448 × 1086 |
| [EVF-B2](png/EVF-B2.png) | Thẩm định mô hình thủy điện | 1448 × 1086 |
| [EVF-B3](png/EVF-B3.png) | Công trường đập thủy điện | 1448 × 1086 |
| [EVF-B4](png/EVF-B4.png) | Đập thủy điện đã vận hành | 1448 × 1086 |
| [EVF-C1](png/EVF-C1.png) | Hồ chứa nhìn từ trên cao | 1448 × 1086 |
| [EVF-C2](png/EVF-C2.png) | Nhiệt điện than ven biển | 1448 × 1086 |
| [EVF-C3](png/EVF-C3.png) | Cánh đồng pin mặt trời | 1448 × 1086 |
| [EVF-C4](png/EVF-C4.png) | Điện gió ven biển | 1448 × 1086 |
| [EVF-C5](png/EVF-C5.png) | Sân trạm biến áp | 1448 × 1086 |
| [EVF-D1](png/EVF-D1.png) | Hồ chứa cạn mùa khô | 1672 × 941 |
| [EVF-D2](png/EVF-D2.png) | Khu công nghiệp lúc chạng vạng | 1672 × 941 |
