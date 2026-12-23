> Nguồn nguyên văn: ASEANSC_AI_Video_Factory_V2100_RC9_Clean_Photo.zip :: skills/video-factory/references/fidelity-workflow.md

# V1.6 — Reference Video Fidelity Master

## Thực thi
- `python fidelity.py reference.mp4 profile.json` đọc video dọc thực tế, xuất SHA-256, thông số video, 4 FPS (270×480), cut candidates và từng đoạn ứng viên. Không nhập video tham chiếu vào asset registry. Không sao chép footage, logo, nội dung, giọng.
- `python fidelity.py candidate.mp4 comparison.json --reference profile.json` đo cùng bộ chỉ tiêu. Hồ sơ bất kỳ có thể đo/so sánh; chế độ tự grade renderer hiện dùng `reference-fingerprint.json` đóng gói từ mẫu ban đầu. Không tự sửa/ghi đè profile gốc.
- `python render.py project.json out_new`: mặc định tương thích V1.5, chỉ thêm grade nếu `reference_style` là true. Dùng luma/saturation trung vị 60% đầu, giới hạn mục tiêu luma 45–155, saturation 25–110; giới hạn dịch luma −30 đến +85, hệ số màu 0,45–1,15. Grade nền trước transition và trước lớp đồ họa/nguồn/phụ đề. Không thay đổi số liệu, lời đọc hay timeline. Không hạ cỡ chữ để lấy điểm. `render_v150.py` là đối chứng nguyên bản.
- `fidelity_qa.json`: profile, điểm toàn bộ và holdout 40% cuối, B-roll ledger từ thời lượng scene/registry. Chạy `test_fidelity.py`; kiểm tra hồi quy các test V1.5.

## Phương pháp và giới hạn
- Shot Detection: mean absolute luma delta ≥18 và khoảng cách histogram Bhattacharyya ≥0,27, tối thiểu 0,75 giây giữa ứng viên. Có thể bỏ qua cut mềm/nhanh hoặc nhầm chuyển động đồ họa. Không gọi là ground truth shot list.
- Layout Matching: mask sáng gần trung tính + vùng liên thông dạng chữ nhật. Tính diện tích và trọng tâm. Có thể nhầm vật thật, bỏ sót thẻ tối/màu. Visible-background proxy = 1 − diện tích hộp sáng, không phải tỷ trọng footage thực.
- Visual Density: Canny edge share; Typography Matching: kích thước, mật độ thành phần nhỏ tương phản cao (blackhat/tophat). Không OCR hoặc nhận dạng font. Không chứng nhận chữ đúng.
- Motion Signature: median pixel delta toàn màn hình và vùng rìa; Pacing Matching: ứng viên cut/phút. Clip ngắn khác thời lượng gốc nên tỷ lệ cut không ổn định.
- B-roll: `reference-annotations.json` là nhận xét trực quan 1 midpoint/đoạn, không phải đo thời lượng footage thật. `broll_audit` báo tỷ trọng frame của loại tài sản chính được khai báo, không đo diện tích hiển thị hay xác minh nguồn gốc. Không dùng proxy để tuyên bố có cảnh quay thực.
- Score = 100 × tổng w exp(−|x−r|/tolerance)/tổng trọng số đo được; 11 chỉ tiêu, trọng số/tolerance cố định trong SPEC. Không có dữ liệu thì UNMEASURED và báo measured_weight. Không có ngưỡng thương mại hay chứng nhận cảm nhận. Tách hoàn toàn Broadcast QA; P0 không bù trừ bằng score. Hiệu chỉnh chỉ màu nền, chưa tự điều chỉnh layout, chữ, nhịp dựng hoặc footage thật. Đối chứng 540×960 13,57 giây, Full HD V1.6 chưa nghiệm thu; V1.5 giữ nguyên tính năng Full HD. Không phát sinh phí; Runway/ImageGen vẫn theo quyền và chi phí đã duyệt.
