> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/editorial-workflow.md

# V2.7 — Autonomous Editorial & Quality Control Master

## Phạm vi
Chế độ phục hồi cục bộ **bản nháp đã qua V2.6** có timeline cố định, H.264 không B-frame, 1080×1920, 30 FPS, timebase 1/15360, AAC mono 48 kHz, 90–180 giây, mỗi cảnh bắt đầu bằng keyframe. Không thay renderer V2.6. Không tự sửa nội dung nghiên cứu hoặc tự phát hành. Không cần Gateway, không gọi provider.

## Chuẩn bị kho đối chứng độc lập
- Giữ riêng `REFERENCE/master.mp4`, `project.json`, `master.srt`, `word_timing.json`, `claims.json` (ledger có map `claims` với value/unit/evidence/basis), `broadcast_qa.json`, `semantic_qa.json`. Khóa dữ liệu từ quá trình nghiên cứu đã nghiệm thu; không tạo baseline từ chính bản đang lỗi. Xác minh project/ledger theo bộ evidence gốc trước khi tạo lock; prior QA và local lock không phải chữ ký chứng thực. Tách kho đối chứng khỏi bản làm việc; không chỉnh tay lock nhằm ép PASS.
- `PRIOR` là report thật `story_qa.json` V2.6, có ứng viên được chọn, 13 cổng và 5 tiêu chí cải tiến. Lấy số frame từng cảnh từ semantic QA, đúng thứ tự. Kiểm tra asset rights và tất cả gate V2.6 trước khi khóa. Thiếu sidecar/ledger/QA hoặc không có bản chuẩn đáng tin cậy => BLOCKED, yêu cầu render lại theo quy trình đã có; không giả PASS.

## CLI
Tại thư mục references, dùng Python + FFmpeg/ffprobe + các phụ thuộc V2.6. Ví dụ các biến frame là **số frame đã xác minh**, không tự ước lượng:
```
python editorial.py lock REFERENCE PRIOR 452 278 644 635 467 528 525 457 --out REFERENCE_LOCK.json
python editorial.py audit CANDIDATE REFERENCE_LOCK.json --out BEFORE_QA.json
python editorial.py repair CANDIDATE REFERENCE REFERENCE_LOCK.json NEW_OUTPUT
```
CLI audit trả 2 nếu BLOCKED. `repair` thực hiện một vòng phục hồi, kiểm định lại, chỉ commit thư mục mới khi mọi cổng đạt; không ghi đè nguồn. Nếu không phục hồi được hoặc timeline/codec thay đổi, dừng để review và dựng lại theo V2.6. Không retry vô hạn. Có thể dùng `test_editorial.py UAT_ROOT` với hồ sơ HPG thực gồm clean/defective/repaired_final và reference_lock_final.json, do host chuẩn bị; không đóng gói dữ liệu nghiên cứu vào plugin. Không giả chạy kiểm thử nếu thiếu fixture.

## Module
- Editorial Intelligence + Financial Fact Checker: kiểm field/claim/value/unit và toàn bộ SHA sidecar, đối chiếu 9 claim UAT với ledger và semantic map; không suy diễn fact mới. Không xác minh nguồn độc lập hay kiểm chứng văn xuôi bất kỳ.
- Visual QA: probe và SHA payload H.264 từng phân cảnh, toàn bộ decode, lấy mẫu 10 FPS phát hiện đen và gần tĩnh; packet mismatch chỉ phát hiện nội dung thay đổi, **không OCR, không định danh che chữ bằng AI**. Kiểm tra layout trace đã khóa và trực quan mẫu cần người duyệt.
- Subtitle QA: kiểm transcript/token, thứ tự, biên mẫu, tái tạo SRT byte/logic; không nghe và không sửa chính tả tự động. Lỗi transcript thật cần phê duyệt kịch bản mới.
- Audio QA: AAC packet hash/timebase, độ lệch A/V, PCM giải mã, RMS từng cảnh, mức giảm >=12 dB so bản chuẩn, clipping, LUFS, True Peak. Không chứng minh phát âm/forced alignment.
- Scene Repair: chia theo keyframe và số frame, khôi phục chunk chuẩn của cảnh sai, stream-copy các cảnh đúng, phục hồi track AAC chuẩn khi sai, phục hồi sidecar chuẩn. Không tổng hợp lại hình hoặc âm thanh; kết quả MP4 có container hash mới. Không cắt/giãn lời. Nếu không có chunk chuẩn, phải quay lại renderer V2.6, không tự tạo nội dung thay thế.
- Autonomous Critic + Quality Optimization Loop: kiểm tra quy tắc xác định từ bản đối chứng, một vòng tối đa, rollback/no output nếu fail. Không phải tác nhân AI độc lập.
- Regression Protection: 11 cổng phục hồi; khóa payload, project, ledger, SRT, timing, đo lại Broadcast (layout trace đã khóa), Fidelity/holdout, motion, decode, audio, duration. Cổng semantic bảo toàn nội dung đã nghiệm thu qua packet/sidecar, không tính lại căn chỉnh âm học. Không gọi `TECHNICAL_RECOVERY_PASS` là chứng nhận thương mại.
- Publication Readiness Gate: luôn `BLOCKED_PENDING_HUMAN_REVIEW`; giữ premium bị khóa nếu chưa đủ quyền/công cụ. Kiểm duyệt dữ liệu, phát âm, hình ảnh, quyền phân phối trước phát hành. Không đưa bản cố ý cài lỗi ra công chúng.

## Kết quả UAT thực tế
HPG V2.6: 3986 frame, 8 cảnh, 132,87 s. Tiêm lỗi riêng cảnh 3 đen, cảnh 7 che chữ, cảnh 5 mất tiếng, project sai P/E, SRT sai số và token overlap. Phục hồi cảnh 3,7; giữ sáu cảnh đúng, phục hồi AAC/sidecar; 215 khung đen trong mẫu -> 0. Kết quả đã kiểm tra gói H264/AAC, không phải rerender từ storyboard. Mô hình neural/footage thật không nghiệm thu. Test V2.7 không chứng minh khả năng nhận diện lỗi chưa có bản chuẩn. Không đưa số test sai vào báo cáo thị trường.
