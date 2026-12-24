# TED — Ghi chú mô hình v2 (chuẩn tổ chức/FDI)

Chốt 23/12/2026. Code: `pipeline/ted_model.py --v2` (v1 giữ nguyên, chạy
không tham số). Kết quả máy đọc: `model-results-v2.json`; Excel công thức
sống: `mo-hinh-TED-v2.xlsx`; phụ lục IS/BS/CF 2019-9T2026:
`financial-appendix.json`. Ba kịch bản **không xác suất, không bình quân,
không phải giá mục tiêu hay khuyến nghị**. Giá neo 112.900 đ/cp 21/12/2026
khớp 300 cp — neo yếu, mọi "% so giá" chỉ là bối cảnh.

## Kết quả chính (đ/cp trừ khi ghi khác)

| Kịch bản | DT 2027 (rail) | DT 2028 | DT 2030 | EPS27 | EPS28 | P/E27 | DCF lõi | Trung Kính | SOTP DCF+TK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Thận trọng | 2,100 (450 rail) | 2,200 | 2,400 | 7,745 | 8,302 | 46,470 | 43,050 | -22,466 | 20,584 |
| Cơ sở | 2,800 (1,050 rail) | 3,100 | 3,450 | 15,276 | 17,158 | 122,208 | 134,443 | -8,361 | 126,082 |
| Tích cực | 3,400 (1,550 rail) | 3,900 | 4,400 | 20,784 | 24,577 | 197,448 | 243,684 | +10,643 | 254,327 |

Doanh thu tính tỷ đồng. P/E 2028 và PV của nó, EV điều chỉnh/EBITDA 2027
(3.91x/5.23x/6.28x)
nằm trong JSON/Excel.

## Cầu nối doanh thu — đọc đúng bản chất

Doanh thu tách lõi (đường bộ/cầu-hầm/cảng/giám sát/khác) và đường sắt/metro
ghi nhận. Tổng 2027 khớp v1 (2.100/2.800/3.400 tỷ) để liên tục; 2028-2030 là
ƯT mới. Doanh thu rail cộng dồn 2027-2030 hàm ý:
2,100 /
5,200 /
7,900 tỷ. Đặt cạnh tổng gói
liên danh đường sắt/metro đã biết (>11.500 tỷ, gồm TV-02 10.243,3 tỷ 30 tháng,
PMC metro 5 754,6 tỷ 60+60 tháng, FS metro 476,7 + 323,7 tỷ), kịch bản cơ sở
hàm ý TED nhận phần việc rất lớn của các gói này cộng gói mới chưa trúng —
đây là giả định gánh kết quả và là CKC lớn nhất của mô hình. Hợp đồng ký
2025 là 3.785 tỷ (dòng chảy), không phải backlog tồn; TED không công bố
backlog còn lại.

## Vốn lưu động và tiền tự do thật

Dự phóng BS/CF rút gọn theo ngày: phải thu 115/105/95 ngày, dở dang 60/52/45
ngày, tạm ứng+doanh thu chờ phân bổ chuẩn hóa dần về 120/140/155 ngày doanh thu
(thận trọng/cơ sở không rơi một năm), trích lương/
chi phí 18/17/16% doanh thu (neo 30/09/2026: 103/51/155 ngày và 510,6 tỷ
trích). CFO vì thế không còn là LNST x 85% mù: năm doanh thu nhảy, phải thu/
dở dang hút tiền và tạm ứng chuẩn hóa xuống làm CFO thấp hơn lợi nhuận rõ rệt
(xem forecast từng năm trong JSON). Tiền tự do thật = tiền+báo cáo trừ tạm
ứng/chờ phân bổ: mở đầu chỉ 9.8 tỷ tại 30/09/2026 dù tiền báo cáo
1.117,1 tỷ. Cổ tức mẹ giữ 25 tỷ/năm (2.000 đ/cp) + cổ tức thiểu số ƯT
18/22/26 tỷ; capex lõi 15/18/22 tỷ, chưa gồm vốn tự có Trung Kính (SOTP riêng).

## DCF lõi và SOTP

DCF trên FCF hợp nhất 2027-2030 (CFO trừ capex lõi), terminal trên FCF 2030
chuẩn hóa vốn lưu động, chiết khấu 16/15/14% (gồm chiết khấu thanh khoản
UPCoM/quy mô nhỏ), tăng trưởng cuối 1,5/2/2,5%; thiểu số trừ theo tỷ trọng
kinh tế 24/20/19% giá trị hợp nhất (không theo sổ sách 101,8 tỷ), cộng tiền tự do mở đầu 9.8 tỷ, trừ nợ
vay 2,0 tỷ. Tỷ trọng terminal và PV từng phần trong JSON — terminal vẫn gánh
phần lớn giá trị, tổ chức tài chính cần đọc cùng độ nhạy. SOTP = DCF lõi +
NPV 10 Trung Kính; bản P/E27 + Trung Kính là kiểm chứng chéo. Không cộng cả
hai. Nếu mua lại cổ phần công ty con, giá giao dịch thật (CKC 10-11/2026) sẽ thay
tỷ trọng kinh tế giả định này.

## 10 Trung Kính — khoảng ƯT, không bịa pháp lý

Số công bố: tổng vốn 874,923 tỷ, tự có 175 tỷ, huy động 699,923 tỷ, sàn xây
dựng ~42.880 m², 28 tầng nổi + 3 hầm, QII/2025-QII/2029, hoạt động 50 năm.
Chưa công bố: pháp lý đất/giấy phép, giá thuê, tỷ lệ lấp đầy, phần tự dùng,
phương án huy động (vay/hợp tác), tiến độ giải ngân thật — tất cả CKC.
Mô hình ƯT: NOI ổn định = 4/6/8% tổng vốn, cap rate 7,5/7,0/6,5%, giá trị ổn
định trừ vốn huy động còn nợ, chiết khấu 13/12/11% (thận trọng trễ 1 năm), trừ
PV vốn tự có 175 tỷ rải 2027-2029. Kết quả NPV thuộc TED:
-280.8 / -104.5 /
133.0 tỷ, tức
-22,466 / -8,361 /
+10,643 đ/cp. Đọc: dự án chỉ tạo giá trị
rõ khi NOI yield trên tổng vốn vượt chi phí huy động và cap rate thị trường;
ở thận trọng nó phá giá trị vì vốn huy động gấp 4 lần vốn tự có. Nếu tòa nhà
cho thuê thương mại đầy đủ theo giá thị trường khu Trung Kính, NOI có thể cao
hơn khung yield-on-cost này; ngược lại nếu chủ yếu tự dùng hoặc pháp lý chậm,
giá trị ròng thấp hơn. Nếu 699,9 tỷ huy động là vốn đối tác góp theo tỷ lệ
thay vì nợ dự án, NPV/cp tương ứng là
-6,439 /
-2,667 /
+1,195 đ/cp — khoảng
giữa hai cách hiểu cấu trúc vốn chính là bất định cần khóa khi có phương án
huy động thật. Kịch bản thận trọng SOTP cộng dồn hai cú sốc (lõi yếu + Trung
Kính trễ/NOI thấp) nên đọc như stress test, không phải mức sàn giá trị.
Không dùng khoảng này như thẩm định bất động sản.

## Peers mở rộng

Ngoài peers VN v1 (P/E 4,1-8,2x), thêm tư vấn hạ tầng Nhật (Chodai/PDT 9,1x,
Nippon Engineering Consultants 7,8x, Kyowa 4,7x trailing tại 11/12/2026,
valueinvesting.io) — gần mô hình TED nhất — và tư vấn toàn cầu forward P/E
13,2-18,8x (AECOM/WSP/Jacobs/Stantec/Arcadis, 18/12/2026, nguồn thứ cấp
markets.digantdc.com, cần kiểm chứng lại trước phát hành). Khoảng cách TED
(P/E kịch bản 6,0-9,5x) so với toàn cầu là chiết khấu quy mô/thanh khoản
UPCoM/quản trị/quốc gia, không tự nó chứng minh rẻ. Kỳ và nguồn từng peer
trong JSON/Excel; không bình quân peers thành một P/E duy nhất.

## Độ nhạy và reverse

EPS 2027 cơ sở 15,276 đ/cp. Rail doanh thu
±300 tỷ đổi EPS khoảng ±1.900 đ/cp; biên gộp ±1 điểm % đổi khoảng ±1.400
đ/cp; thiểu số 20%→25% giảm EPS khoảng 950 đ/cp. Phải thu chậm thêm 30 ngày
khóa khoảng 230 tỷ tiền mặt ở doanh thu cơ sở (chưa tính dự phòng). Số đầy đủ
trong JSON/Excel. Reverse tại giá 112.900 đ/cp: ở P/E 8,0x thị trường hàm ý
EPS 14,112 đ/cp, LNST mẹ
176.4 tỷ và doanh thu khoảng
2,578 tỷ (rail khoảng
828 tỷ với lõi cơ sở) —
tức giá đã trả cho phần lớn kịch bản cơ sở 2027, chưa trả cho tích cực, nhưng
cũng chưa chiết khấu đủ rủi ro phần việc CKC và thanh khoản 300 cp.

## Giới hạn còn lại

Phần việc TV-02/metro, backlog tồn, tuổi nợ phải thu, thu hồi dở dang theo dự
án, pháp lý/giải ngân Trung Kính, giá mua lại thiểu số công ty con và chủ sở
hữu cuối Red One vẫn CKC. Dự phóng 2028-2030 chưa có neo hợp đồng ký từng năm.
Mô hình chưa tính trích quỹ khen thưởng/phúc lợi trừ khỏi EPS, thuế/phạt còn
lại sau thanh tra, hay tăng vốn cổ tức cổ phiếu trong chiến lược 2026-2035.
