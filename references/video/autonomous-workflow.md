> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/autonomous-workflow.md

# V2.2 – Autonomous Research Director Master

## Phạm vi
Nghiên cứu một mã, so sánh cùng quý hai năm, profile steel/corporate/bank/securities/insurance, tối đa sáu chỉ tiêu. Profile do ChatGPT xác minh ngành thực tế; không tự suy diễn theo ticker. Dữ liệu bắt buộc là TCBS quý riêng lẻ và trích xuất báo cáo hợp nhất gốc cùng kỳ, có cơ sở tương đương. V2.0 annual, V2.1 TTM, valuation, scenario và multi-asset vẫn dùng module cũ. Không thay đổi renderer. Các profile khác ngoài steel đã kiểm thử kế hoạch/logic, chưa UAT MP4 nguồn thật. 

## Điều phối nghiên cứu
1. `plan(request)` nhận entity, profile, year, quarter, target_seconds (90–180), extra_metrics tùy chọn từ ontology ngành. Trả về endpoint chính xác và nhiệm vụ tìm công bố gốc. Chi phí trả phí mặc định 0.
2. ChatGPT gọi connector đã được cấp quyền, ghi receipt thực (source, tool, request, unit, scope, period_type, rows); không dùng sample quote, không gửi thông tin bí mật. Với issuer, ghi từng observation (entity, metric, period YYYYQn, scope consolidated, period_type standalone_quarter, unit VND, value số gốc, URL, locator, basis). Cơ sở tương đương phải do nguồn và người nghiên cứu xác nhận; không tự tạo nhãn same-basis. TCBS provider_reported chỉ dùng đối chiếu số làm tròn; không tự chứng thực scope. Chỉ thu thập trường cần thiết. Lưu quyền phân phối riêng; quyền truy cập không đồng nghĩa quyền phân phối.
3. `assess(bundle)` kiểm schema, nguồn, đơn vị, duplicate, kỳ, tính tương đương, dấu chi phí. Source graph ghi SHA-256 receipt/extract, cạnh đến fact, cạnh đến chỉ tiêu tính toán. Dữ liệu thực được ưu tiên theo báo cáo gốc VND; biểu đồ dùng tỷ đồng làm tròn, growth/margin tính từ VND gốc. Nếu chỉ tiêu thiếu/khác, P0; không tùy tiện chọn nguồn thuận luận điểm.
4. `repair_requests(assessment, attempt)` tạo danh sách yêu cầu truy xuất lại theo đúng chỉ tiêu/kỳ; host phải thực hiện và ghi log. Tối đa hai vòng (0,1); tại 2 trạng thái BLOCKED_EXHAUSTED. Không tự thay giá trị. Nếu thiếu quyền, chi phí, nguồn, dừng; không hạ cổng. Đây là orchestration có host thực thi, không phải agent mạng tự trị.
5. `compile_project(bundle)` chỉ khi đủ cặp dữ liệu. Tạo thesis theo dấu tăng/giảm, giữ chỉ tiêu bất lợi (chi phí lãi vay, dự phòng), chọn biểu đồ theo số metric, nhóm tăng trưởng tối đa bốn, thêm biên gộp nếu có. Dữ liệu là observation lịch sử, không gán nguyên nhân, dự báo, giá mục tiêu. Khung diễn giải theo ngành là rule library, không phải LLM độc lập. Kiểm tra make(template) trước render. 
6. `python autonomous.py BUNDLE PROJECT --out OUTPUT_NEW` sinh ledger/project, chạy renderer V1.9 với longform, semantic align, reference grade, adaptive layout. Khi gián đoạn, dùng `render.py PROJECT OUTPUT --resume` đúng môi trường/đầu vào, rồi gọi `gate(bundle,project,out)` và ghi QA. 
7. Gate kiểm nguồn, project lock, decode, Full HD, Broadcast P0, Longform, Continuity, 90–180s, Semantic, Fidelity measured, 0 paid provider calls. Không ép thời lượng bằng kéo giãn/cắt dữ liệu. Không coi Fidelity là độ giống cảm nhận. Cổng xuất bản luôn BLOCKED_PENDING_HUMAN_REVIEW; không tự phân phối. `python test_autonomous.py BUNDLE` chạy UAT fixture HPG thực đã thu thập; test biến đổi được ghi rõ synthetic structural tests, không được sử dụng làm dữ liệu nghiên cứu.

## Ví dụ cấu trúc yêu cầu
```json
{"entity":"HPG","profile":"steel","year":2026,"quarter":3,"target_seconds":150}
```
Không có mặc định mã/kỳ/số liệu; sử dụng mã người dùng yêu cầu. Các chỉ tiêu không hỗ trợ cần mở rộng mapping bằng bằng chứng trước khi đưa vào video. V2.2 không tự phân tích mọi PDF, không có truy cập mạng trực tiếp từ Python, chưa có giọng neural hay cảnh quay đời thực được nghiệm thu. HPG UAT sử dụng nguồn báo cáo gốc và TCBS, không dùng giá thị trường, không định giá. Các bước tìm nguồn/counterevidence không chứng minh độc lập về tính đầy đủ mọi rủi ro. Human review yêu cầu kiểm nội dung, hình ảnh, âm thanh, quyền phân phối trước xuất bản.
