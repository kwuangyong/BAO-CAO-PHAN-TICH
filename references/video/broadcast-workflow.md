> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/broadcast-workflow.md

# Broadcast Quality Master V1.5

## Phạm vi
Bộ kiểm định kỹ thuật bằng mã, không phải tiêu chuẩn truyền hình chính thức hoặc chứng nhận phát hành. Kế thừa renderer V1.4 và quyền/chi phí V1.2–V1.4. Runtime cần Python, Pillow, NumPy, ffmpeg, ffprobe, font Việt; eSpeak nếu dùng giọng nháp. Không Gateway và không chi phí ngoài trong native.

## Quy trình
1. Khóa nguồn, dữ liệu, storyboard, audio và asset registry. Lập plan bằng Director như V1.4.
2. `python render.py PROJECT_JSON NEW_OUTPUT_DIR`: auto_repair kiểm tra chrome cũ/mới trước render, sửa chữ nhận diện/nguồn/footer với panel đặc, tăng cỡ chữ metadata 12 lên 14 logical px. Không sửa đồ thị, lời đọc hay phụ đề; từ chối nếu sửa gây lỗi vùng an toàn. Nếu source quá dài hoặc typography tràn, yêu cầu thiết kế lại, không cắt dữ liệu.
3. Sau dựng, full decode và đo loudness theo V1.4, broadcast.py đọc MP4 thật, đo timeline/khung hình, lấy mẫu 10fps, trace text và karaoke, ghi broadcast_qa.json. Báo cáo cả lỗi chưa giải quyết.
4. AUDIT nội bộ: `python broadcast.py OUTPUT_DIR ORIGINAL_ASSET_ROOT` (thêm --baseline chỉ với bản V1.4). Cần project.json, qa.json, word_timing.json, master.mp4 và assets gốc có quyền. Kiểm tra full decode và loudness lại; không dùng để kết luận video tùy ý không có hồ sơ.
5. Bàn giao DRAFT, MP4, SRT, ledger, project, QA, broadcast_qa. Duyệt khung hình, giọng, thông tin, quyền và thẩm mỹ bằng người có thẩm quyền trước phát hành.

## Ngưỡng nội bộ
| Mục | Ngưỡng | Mức |
|---|---|---|
| BQ01 | Cỡ chữ đồ họa >=12, metadata >=14 logical px trên lưới 540x960 | P1 |
| BQ02 | Bbox x=32..505, y=45..850; karaoke y<=818 | P0 |
| BQ03 | Tỷ lệ tương phản luminance >=4,5:1; min trên rectangle nền đặc | P1 |
| BQ04 | Nền alpha trong suốt: chưa biết, không tính điểm; karaoke dùng giới hạn xấu nhất của nền trắng dưới plate đen alpha 225 | P2 |
| BQ05 | Isolated graphics pixel delta >0,05 tại mẫu 0/.35/.75/1.5/2.5s | P1 |
| BQ06 | >=98% mẫu luma <=16: ứng viên frame đen, 10fps 135x240 | P0 |
| BQ07 | Mean abs delta <=0,20 kéo dài >=1,5s: gần tĩnh cần review | P1 |
| BQ08 | Max sai lệch stream/start/expected <=1 frame +2ms; nb_frames khớp; token bounds trong lời đọc và thứ tự hợp lệ | P0 |
| BQ09 | Base format, decode, duration gate | P0 |
| BQ10 | LUFS -16 ±1,5, TP <=-1 dBTP; silent demo chưa đo | P0 nếu FAIL; P1 nếu chưa đo |
| BQ11 | Nội dung, quyền pháp lý, phát âm, cảm nhận hình ảnh và đồng bộ âm học cần người duyệt | P1 |

Điểm = 20 typography +20 safe zone +20 contrast +10 isolated motion +10 không có frame đen tại mẫu +10 A/V timeline +10 loudness. Các thành phần chữ là tỷ lệ dòng đạt, contrast unknown không được điểm. Near-static, quyền và nội dung là cảnh báo riêng, không được bù bởi điểm. P0 luôn BLOCKED_P0. Không P0 vẫn TECHNICAL_DRAFT_REVIEW_REQUIRED. Độ sắc nét median variance Laplacian chỉ proxy, không quy đổi điểm. Đo frame 10fps có thể bỏ sót lỗi ngắn, không OCR, không kiểm định ngữ nghĩa hay chứng nhận âm học. Vùng an toàn là thiết kế nội bộ, không bảo đảm UI mọi nền tảng.

## Hồi quy
`python test_broadcast.py`, `python test_motion.py`, `python test_visual.py`, `python test_audio.py`, `python test_director.py`. So sánh trước/sau bằng cùng story, frame count, word timing, SRT, PCM master. Kiểm tra hash các module bảo toàn. Tệp lỗi tổng hợp là fixture, không phải thị trường. Không giả PASS khi thiếu dữ liệu.
