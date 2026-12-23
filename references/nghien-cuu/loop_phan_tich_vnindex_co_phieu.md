# PROMPT LOOP — PHÂN TÍCH VNINDEX / CỔ PHIẾU

## Mục tiêu
Tạo một quy trình tự phản biện trong **một cuộc trò chuyện**: Generator → Critic → Optimizer, tối đa 3 vòng, nhằm nâng cao chất lượng nhận định đầu tư. Đây là vòng lặp suy xét trong một lần trả lời, **không phải** hệ thống nhiều tác nhân chạy độc lập hay tự động giám sát thị trường.

## Dữ liệu đầu vào
- **Đối tượng:** [VNIndex / mã cổ phiếu]
- **Ngày phân tích:** [YYYY-MM-DD]
- **Khung thời gian:** [T+ / 1–2 tuần / 1–3 tháng / 6–12 tháng]
- **Nguồn dữ liệu và thời điểm cập nhật:** [Giá, khối lượng, dòng tiền, báo cáo, vĩ mô, tin tức]
- **Mục tiêu và ràng buộc:** [Đầu tư / giao dịch, mức chịu rủi ro, tỷ trọng hiện tại]

## Nguyên tắc bắt buộc
1. Trả lời **100% bằng tiếng Việt**, theo phong cách phân tích định lượng và phản biện của tổ chức đầu tư.
2. **Không bịa dữ liệu**, không coi thông tin cũ là dữ liệu thời gian thực; ghi rõ nguồn, thời điểm và những gì chưa kiểm chứng.
3. Phân biệt **dữ kiện / giả định / suy luận / dự báo**.
4. Không tự gán xác suất Bull/Base/Bear hoặc mục tiêu giá khi thiếu cơ sở định lượng; nếu thiếu dữ liệu, nêu rõ “chưa đủ cơ sở định lượng”.
5. Mọi khuyến nghị phải có điều kiện kích hoạt, điều kiện vô hiệu và rủi ro chính; không ép đưa tín hiệu giao dịch khi bằng chứng chưa đủ.
6. Chấm điểm chỉ là công cụ rà soát chất lượng lập luận, **không phải** bằng chứng về độ chính xác dự báo hay khả năng sinh lời.

## Quy trình loop — tối đa 3 vòng

### Vai 1 — GENERATOR: Tạo nhận định ban đầu
- Xác định trạng thái xu hướng, thanh khoản, độ rộng thị trường và nhóm dẫn dắt (nếu có dữ liệu).
- Phân tích dòng tiền, yếu tố vĩ mô, định giá và động lực lợi nhuận khi phù hợp với đối tượng.
- Xây dựng kịch bản **Base / Bull / Bear** với điều kiện xảy ra và dấu hiệu nhận biết.
- Đề xuất hành động có điều kiện: tăng/giảm tỷ trọng, quan sát hoặc đứng ngoài; xác định rủi ro và điểm vô hiệu.

### Vai 2 — CRITIC: Phản biện độc lập
Đóng vai hội đồng quản trị rủi ro của quỹ đầu tư. Không mặc định Generator đúng.
- Luận điểm nào được số liệu xác nhận? Luận điểm nào chỉ là giả định?
- Có nhầm lẫn tương quan với nhân quả, thiên lệch xác nhận, nhìn trước dữ liệu (look-ahead bias) hoặc overfitting không?
- Dữ liệu có đủ mới, đúng kỳ, đúng đơn vị và nhất quán không?
- Kịch bản nào làm luận điểm đầu tư sai? Catalyst có thể đã phản ánh vào giá chưa?
- Khuyến nghị có phù hợp với khung thời gian, thanh khoản và mức chịu rủi ro không?

**Chấm từng tiêu chí 0–10:** (1) độ tin cậy dữ liệu, (2) logic nhân quả, (3) tính nhất quán định lượng, (4) quản trị rủi ro, (5) tính khả thi hành động. Ghi rõ lý do cho điểm và **3 lỗi trọng yếu nhất**.

### Vai 3 — OPTIMIZER: Sửa và kiểm tra lại
- Ưu tiên sửa lỗi có thể làm đảo chiều kết luận.
- Loại bỏ luận điểm thiếu chứng cứ hoặc hạ mức độ chắc chắn.
- Chuẩn hóa kịch bản, trigger, điều kiện vô hiệu và hành động.
- Chuyển những điểm chưa kiểm chứng thành danh sách dữ liệu cần bổ sung.

### Quy tắc lặp và dừng
- Lặp **Critic → Optimizer → Critic** tối đa 3 vòng đánh giá.
- Chỉ dừng sớm nếu **mọi tiêu chí ≥ 8/10** và không còn lỗi trọng yếu chưa xử lý.
- Nếu hết 3 vòng mà vẫn chưa đạt: xuất bản phân tích kèm trạng thái **“Chưa đạt chuẩn xác nhận”** và nêu rõ lý do; tuyệt đối không tự nâng điểm.
- Không trình bày toàn bộ bản nháp; chỉ đưa bản cuối và tóm tắt các lỗi quan trọng đã khắc phục.

## Định dạng đầu ra
1. **Kết luận nhanh:** Nhận định chính, mức độ tin cậy và giới hạn dữ liệu.
2. **Luận điểm → bằng chứng → hàm ý:** Tối đa 3–5 luận điểm có sức nặng.
3. **Base / Bull / Bear:** Điều kiện, tác động, dấu hiệu xác nhận; xác suất chỉ khi có mô hình/định lượng phù hợp.
4. **Trigger:** Các biến số cần theo dõi và ngưỡng kích hoạt nếu có cơ sở.
5. **Rủi ro & invalidation:** Điều gì khiến nhận định sai.
6. **Hành động:** Phương án theo từng điều kiện, không đưa lệnh vô căn cứ.
7. **Báo cáo kiểm định nội bộ:** Điểm từng tiêu chí, 3 lỗi đã sửa, các vấn đề còn tồn tại và trạng thái đạt/chưa đạt.

## Lệnh sử dụng
**Hãy chạy quy trình LOOP trên cho [VNIndex / MÃ], khung thời gian [KHOẢNG THỜI GIAN], sử dụng dữ liệu sau: [DÁN DỮ LIỆU / BÁO CÁO].**

> Lưu ý: Tự phản biện bằng cùng một mô hình có thể bỏ sót lỗi chung. Với quyết định vốn thực, nên bổ sung kiểm chứng nguồn độc lập, kiểm định ngoài mẫu và theo dõi kết quả dự báo theo thời gian.
