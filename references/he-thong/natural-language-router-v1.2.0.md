> Nguồn nguyên văn: ASEANSC_Investment_AI_Pilot_v1.2.0_router_patch.zip :: skills/aseansc-integrated-research/references/natural-language-router-v1.2.0.md

# Natural Language Router V1.2.0

## 1. Xác định nhiệm vụ trước khi gọi công cụ
Đọc yêu cầu mới nhất, đối tượng (mã/nhóm/ngành/chỉ số/tài liệu), loại tác vụ, kỳ và ngày khóa, yêu cầu đầu ra, tệp/hồ sơ đã xác minh. Mốc mặc định là dữ liệu mới nhất thực sự có tại thời điểm nghiên cứu, phân biệt ngày truy xuất với kỳ công bố. Không đoán mã trùng tên hoặc dữ liệu không có. Yêu cầu có từ “phân tích chuyên sâu” chưa đồng nghĩa FULL nếu chỉ phân tích KQKD/ngành/định giá; yêu cầu “làm báo cáo phân tích chuyên sâu [doanh nghiệp]” mặc định FULL, trừ khi phạm vi rõ ràng hẹp hơn. Không yêu cầu lặp lại các thông tin đã có.

## 2. Bảng tuyến chính
| Tuyến | Ý định | Skill cần kích hoạt | Đầu ra mặc định |
|---|---|---|---|
| QUICK | Tra cứu một/vài chỉ tiêu, giá, P/E lịch sử | Integrated + ALGO contract; chọn công cụ theo schema | Dữ liệu, nguồn, kỳ, đơn vị, cảnh báo |
| RESEARCH | Phân tích ngành/doanh nghiệp/KQKD/sự kiện, tổng hợp báo cáo | Adaptive → Orchestrator → Central Data → Company Research; Editorial và chuyên môn phù hợp nếu viết | Hồ sơ phân tích, thesis/driver, phản biện; không mặc định định giá/PDF/ảnh |
| VALUATION | Dự phóng, giá trị hợp lý, kiểm tra giá mục tiêu | Adaptive → Orchestrator → Central Data/Company Research phần cần thiết → Deep Valuation → Framework Audit | Mô hình, giả định, kịch bản, độ nhạy, kiểm toán; hoặc phạm vi NO_TARGET |
| FULL | Sản xuất báo cáo phân tích chuyên sâu mới | Adaptive → Orchestrator → Central Data → Company Research → Deep Valuation → Framework Audit → Content Production → Slide Image Production → nghiệm thu | Workbook, PDF 42 trang, 42 ảnh thật theo 5 đợt, hồ sơ QA |
| UPDATE | Cập nhật báo cáo/mô hình cũ khi dữ liệu mới | Adaptive → Orchestrator → đọc hồ sơ cũ → dữ liệu delta → đánh giá phụ thuộc → cập nhật các Skill bị ảnh hưởng → QA | Phiên bản mới; không tái tạo phần còn hợp lệ |
| RESUME | Tiếp tục nhiệm vụ dở | Adaptive → Orchestrator → checkpoint thực → Skill ở bước chưa đạt đầu tiên | Phần tiếp nối, checkpoint cập nhật |
| AUDIT | Kiểm tra/sửa số liệu, luận điểm, công thức, mô hình hoặc báo cáo | Adaptive → Framework Audit; dùng Central Data/Deep Valuation/Content khi cần sửa | Audit_40 theo phạm vi áp dụng, lỗi và khắc phục, trạng thái thật |
| IMAGE-42 | Tạo đủ bộ ảnh từ nội dung có căn cứ | Adaptive → Orchestrator → kiểm nội dung/mô hình → Slide Image Production | 42 ảnh thật riêng theo 5 đợt, QA trực quan |
| RENDER-PAGE | Tạo/sửa một hoặc một nhóm trang đã chỉ định | Adaptive → Slide Image Production; truy vết nguồn, đánh giá lan truyền nếu sửa số | Trang yêu cầu và các trang liên quan bị ảnh hưởng có giải thích |
| RESUME-IMAGES | Tiếp tục đợt ảnh đang làm | Adaptive → Slide Image Production → checkpoint ảnh → trang thiếu/lỗi đầu tiên | Ảnh tiếp theo theo đợt, không tạo lại ảnh đạt |

Tên skill tương ứng: `report-adaptive-production`, `report-orchestrator`, `report-01-central-data`, `report-02-company-research`, `report-03-deep-valuation`, `report-framework-audit`, `report-04-content-production`, `report-05-slide-image-production`. Nạp SKILL.md và tài liệu tham chiếu cần thiết khi host cho phép. Với AUDIT, IMAGE-42, RENDER-PAGE và RESUME-IMAGES cũng tuân Adaptive; không bỏ quyền, dữ kiện, kiểm toán hay yêu cầu xác nhận đợt. Nếu chỉ yêu cầu làm PDF từ workbook có sẵn: FULL giới hạn PDF, tái sử dụng dữ liệu và mô hình đã kiểm chứng, chạy audit cần thiết trước nội dung; không tạo ảnh. Nếu yêu cầu định giá + PDF thì VALUATION kèm PDF trong phạm vi định giá, không tự mở rộng thành báo cáo 42 trang. Nếu yêu cầu chỉ nghiên cứu bằng văn bản, không tạo tệp. Các yêu cầu định dạng rõ ràng có ưu tiên hơn mặc định.

## 3. Ưu tiên khi có nhiều tín hiệu
1. Đối tượng và phạm vi người dùng chỉ định, gồm mode rõ ràng, yêu cầu không tạo ảnh, chỉ một trang, chỉ Excel/PDF, chỉ nội dung. Nếu mode và phạm vi xung đột, dùng phạm vi cụ thể hơn; không âm thầm mở rộng.
2. Sửa/tiếp tục một trang hay đợt ảnh có tham chiếu cụ thể ưu tiên trước FULL. Yêu cầu “tiếp tục” không kèm hồ sơ: tìm checkpoint được phép; nếu không có, không tự nhận đã hoàn thành bước nào. Yêu cầu cập nhật nhưng chưa có hồ sơ: ghi rõ không tìm thấy bản nền, dựng phần cập nhật hoặc hồ sơ mới đúng phạm vi, không gọi đó là so sánh phiên bản.
3. Kiểm toán ưu tiên AUDIT nếu mục đích chính là kiểm chứng, kể cả có từ định giá. Khi người dùng đồng thời yêu cầu sửa và bàn giao, thực hiện sửa và kiểm lại trong phạm vi. Không tạo đủ 42 ảnh chỉ vì đang kiểm một công thức.
4. Yêu cầu tạo mới báo cáo đầy đủ chọn FULL; yêu cầu chỉ định giá chọn VALUATION; yêu cầu phân tích ngành/KQKD hoặc nghiên cứu text chọn RESEARCH; tra cứu chọn QUICK. Một pipeline chung có thể xuất nhiều định dạng, không chạy FULL riêng cho từng định dạng. Nhiều mã: xử lý lần lượt hoặc tách hồ sơ độc lập, không trộn đơn vị, giả định và checkpoint; so sánh ngành dùng cùng kỳ và chuẩn hóa.
5. Yêu cầu về prompt, cấu hình, hướng dẫn sử dụng hoặc nâng cấp plugin không phải lệnh sản xuất báo cáo: giải thích hoặc chỉnh sửa theo quyền và công cụ chuyên trách, không tự kích hoạt FULL hay thay đổi plugin khi đang nghiên cứu.

## 4. Quy tắc tái sử dụng và khóa phạm vi
Tìm trong tệp đính kèm, checkpoint thực tế, nguồn nội bộ được phép nếu có. Kiểm tra ticker, ngày khóa, kỳ, phạm vi hợp nhất, nguồn, data/model/report version, trạng thái audit, tệp và hash nếu có. Chỉ tái sử dụng phần đã kiểm chứng và còn hiệu lực. Báo cáo cập nhật dùng impact map: số liệu mới → driver → giả định → ô mô hình → kết quả định giá/kịch bản → luận điểm → trang PDF/ảnh. Mọi sản phẩm phụ thuộc thay đổi được đánh STALE cho đến khi sửa và kiểm lại. Không tự lưu hồ sơ liên phiên khi không có quyền/công cụ; checkpoint có thể bàn giao trong tệp để người dùng tiếp tục. Không tạo thêm quy trình nghiệm thu thay cho contract.

## 5. Điều phối bốn Master Prompt
Đọc bản gốc trong `../../report-04-content-production/references/master-prompts/` hoặc bản tương ứng ở Slide Image Production, không viết đè bằng bản tóm tắt:
- `editorial-v2.txt`: toàn bộ nội dung phân tích, văn phong, luận điểm; kết hợp quy tắc V2.0.10, V2.0.11.
- `report-theme-master.txt`: nhận diện và bố cục xuyên suốt mọi trang thiết kế.
- `financial-performance-master.txt`: bảng/biểu đồ, KQKD, tài chính, dự phóng, định giá theo chức năng trang.
- `industry-research-master.txt`: tổng quan ngành, chuỗi giá trị, cung cầu, cạnh tranh, doanh nghiệp trong ngành.
Khi tạo báo cáo toàn trình, dùng chung brief 42 trang, design system và mapping trang; áp dụng đầy đủ các tiêu chí Master Prompt liên quan trên mỗi trang. Không dùng ảnh tạo sinh thay workbook hoặc dữ liệu; IMAGE-42 yêu cầu công cụ tạo ảnh thực, kiểm từng ảnh. Không thay ảnh bằng raster PDF. Giữ 5 đợt 01–10, 11–20, 21–30, 31–40, 41–42; sau bàn giao đợt 1–4 phải có xác nhận tiếp tục. Không hỏi duyệt từng trang trong đợt nếu còn khả năng thực thi.

## 6. Chiều sâu và phản biện
Central Data phân biệt FACT / ASSUMPTION / FORECAST; nguồn, kỳ và đơn vị. Company Research theo driver và logic nhân quả, ưu tiên 3–5 biến quyết định. Deep Valuation chọn phương pháp phù hợp bản chất doanh nghiệp, không ép DCF; ba kịch bản, độ nhạy, kỳ vọng hàm ý nếu có căn cứ. GENERATOR xây luận điểm, CRITIC kiểm chứng ngược và kiểm giá, OPTIMIZER sửa và loại luận điểm yếu, FRESH-EYES kiểm cuối theo Framework. Đây là các vai phân tích, không giả đã có chuyên gia độc lập. Khi thiếu căn cứ, áp dụng NO_TARGET/PROXY/EXCLUDED/LIMITED đúng Adaptive; không ép MUA. Không lấy giá mục tiêu CTCK khác làm giá của mô hình.

## 7. Kết quả điều phối tối thiểu (nội bộ)
`mode`, `subject`, `as_of`, `scope`, `existing_artifacts_verified`, `reuse_decision`, `skills_required`, `capabilities_verified`, `next_action`, `checkpoint`, `unresolved_gaps`. Chỉ hiển thị tóm tắt khi hữu ích, không đưa quy trình/QA nội bộ lên slide dành cho nhà đầu tư. Khi có Python, `../scripts/router_check.py` kiểm tính nhất quán mode/scope trên tín hiệu ngữ nghĩa đã được hệ thống nhận diện; không phải bộ phân loại tiếng Việt. Khi không có Python, áp dụng bảng quy tắc trực tiếp. Hợp đồng gốc và validator Adaptive vẫn quyết định nghiệm thu. Không coi một routing receipt là sản phẩm báo cáo.
