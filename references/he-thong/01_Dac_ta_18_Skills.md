> Nguồn nguyên văn: ASEANSC_Research_AI_Skills_V1.0-RC.zip :: architecture/01_Dac_ta_18_Skills.md

# Đặc tả 18 Skills — thiết kế, không phải SKILL.md

Tất cả kế thừa snapshot L0–L3; S03 kiểm tra đầu ra theo mức rủi ro. Phụ thuộc tùy chọn chỉ kích hoạt khi thiếu sản phẩm đầu vào phù hợp.

## S01 — Research Core V2.2
- **Vai trò:** Nền
- **Kích hoạt:** Mọi nhiệm vụ
- **Đầu vào:** Yêu cầu; phiên bản chuẩn
- **Đầu ra:** PolicySnapshot
- **Quy trình:** Nạp L0–L3; kiểm nguồn và trạng thái rubric; xác định chuẩn áp dụng
- **Phụ thuộc tùy chọn:** Không có
- **Nền bắt buộc:** Không có
- **Ngoại lệ / ranh giới:** Không chấm điểm hay tự phục hồi rubric
- **Nghiệm thu:** Snapshot có nguồn; khóa chứng nhận V2.2 nếu thiếu nguyên văn
- **Hiệu chỉnh:** CR01, CR02, CR03, CR04, CR05, CR06, CR07, CR08, CR42
- **Kiểm thử:** RT01, RT02, RT03, RT21

## S02 — Correction & Version Control
- **Vai trò:** Nền
- **Kích hoạt:** Mọi nhiệm vụ hoặc sửa đổi
- **Đầu vào:** Yêu cầu; lịch sử; snapshot
- **Đầu ra:** ResolvedRequest; ChangeLog
- **Quy trình:** Phân phạm vi; so phiên bản; giải xung đột; ghi thay đổi
- **Phụ thuộc tùy chọn:** S01
- **Nền bắt buộc:** S01
- **Ngoại lệ / ranh giới:** Không coi bản mới là đã duyệt
- **Nghiệm thu:** Không còn xung đột trọng yếu bị che giấu
- **Hiệu chỉnh:** CR02, CR03, CR20, CR26, CR41
- **Kiểm thử:** RT14, RT19

## S03 — Quality Gate
- **Vai trò:** Kiểm soát nền
- **Kích hoạt:** Trước giao sản phẩm; tại checkpoint
- **Đầu vào:** Snapshot; đầu ra; audit; test; phê duyệt
- **Đầu ra:** GateDecision
- **Quy trình:** Kiểm G1–G6 áp dụng; phân P0/P1/P2; quyết định trạng thái
- **Phụ thuộc tùy chọn:** S01, S02
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không tự sửa sản phẩm hoặc tự cấp phê duyệt
- **Nghiệm thu:** P0 chặn phát hành; thiếu rubric không chứng nhận
- **Hiệu chỉnh:** CR03, CR04, CR05, CR06, CR07, CR08, CR09, CR10, CR42, CR43
- **Kiểm thử:** RT03, RT04, RT15, RT20, RT21

## S04 — Research Analysis
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Nghiên cứu tổng hợp không chuyên biệt; xây luận điểm
- **Đầu vào:** Câu hỏi; bằng chứng; phạm vi
- **Đầu ra:** ClaimRegister
- **Quy trình:** Đặt giả thuyết; lập chuỗi nhân quả; đối chứng; loại trùng; kiểm bao phủ
- **Phụ thuộc tùy chọn:** Không có
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không thay S05–07 hoặc tự cấp giá mục tiêu
- **Nghiệm thu:** Mỗi luận điểm có nguồn hoặc nhãn suy luận và điều kiện bác bỏ
- **Hiệu chỉnh:** CR04, CR05, CR06, CR07, CR08, CR11, CR12, CR20
- **Kiểm thử:** RT01, RT02, RT05

## S05 — Equity Research
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Phân tích mã hoặc DN
- **Đầu vào:** BCTC; giá; cổ phiếu; kỳ; mô hình
- **Đầu ra:** CompanyModel; ClaimRegister
- **Quy trình:** Chuẩn hóa BCTC; phân rã doanh thu/biên; CFO; dự phóng; định giá khi đủ
- **Phụ thuộc tùy chọn:** S04
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không công bố EPS/SOTP/RNAV thiếu đầu vào
- **Nghiệm thu:** Đối soát lợi nhuận mẹ, pha loãng, bất thường, dòng tiền
- **Hiệu chỉnh:** CR07, CR08, CR11, CR13, CR14
- **Kiểm thử:** RT05, RT06, RT07

## S06 — Industry Outlook
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Triển vọng ngành
- **Đầu vào:** Chuỗi giá trị; cung cầu; DN; kỳ
- **Đầu ra:** IndustryModel; ClaimRegister
- **Quy trình:** Phân ngành; driver–KPI–proxy; truyền dẫn; đối chiếu DN; rủi ro
- **Phụ thuộc tùy chọn:** S04, S05
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không cộng gộp DN chồng lấn hoặc đồng nhất mô hình
- **Nghiệm thu:** Tách ngành và DN; dữ liệu có phạm vi; không bịa tăng trưởng
- **Hiệu chỉnh:** CR06, CR07, CR08, CR11, CR12, CR13, CR14
- **Kiểm thử:** RT05, RT06

## S07 — Macro & Market Forecast
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Vĩ mô, VN-Index, chính sách dài hạn
- **Đầu vào:** Dữ liệu vĩ mô; EPS; P/E; cutoff
- **Đầu ra:** MarketModel; ClaimRegister
- **Quy trình:** Kiểm nguồn; chuẩn EPS; mô hình EPS/P/E; độ nhạy; vùng có điều kiện
- **Phụ thuộc tùy chọn:** S04, S05, S06
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không mặc định mục tiêu cũ hay Bull/Bear
- **Nghiệm thu:** Tách mục tiêu cuối kỳ và dao động; không gán xác suất thiếu cơ sở
- **Hiệu chỉnh:** CR07, CR08, CR15, CR16, CR17, CR18, CR19
- **Kiểm thử:** RT06, RT07, RT08

## S08 — Research Audit
- **Vai trò:** Kiểm soát nghiệp vụ
- **Kích hoạt:** Audit nghiên cứu hoặc yêu cầu có mô hình trọng yếu
- **Đầu vào:** Bản khóa; dữ liệu; công thức; claims
- **Đầu ra:** AuditReport
- **Quy trình:** Đối chiếu nguồn; tính lại; kiểm logic kế toán; phân lỗi; tái kiểm
- **Phụ thuộc tùy chọn:** Không có
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không sửa trực tiếp bản bị kiểm; không giả độc lập con người
- **Nghiệm thu:** Lỗi có vị trí, chứng cứ, mức độ, điều kiện đóng
- **Hiệu chỉnh:** CR01, CR03, CR04, CR05, CR06, CR07, CR08, CR09, CR10, CR13, CR14, CR15, CR16, CR17, CR42
- **Kiểm thử:** RT03, RT04, RT05, RT06, RT07, RT21

## S09 — Investment Council
- **Vai trò:** Điều phối nghiệp vụ
- **Kích hoạt:** Khuyến nghị hoặc phản biện thesis
- **Đầu vào:** Claims; model; audit
- **Đầu ra:** CouncilDecision; RevisionRequest
- **Quy trình:** Generator đã có; đọc audit; Critic tìm phản chứng; Optimizer đề xuất sửa; chuyển chủ sở hữu
- **Phụ thuộc tùy chọn:** S04, S05, S06, S07, S08
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không thay S08 hoặc S03; không tự tạo số
- **Nghiệm thu:** Luận điểm giữ/sửa/bỏ có lý do; rủi ro và trigger rõ
- **Hiệu chỉnh:** CR11, CR12, CR13, CR14, CR15, CR16, CR17, CR18, CR19, CR20
- **Kiểm thử:** RT05, RT06, RT08

## S10 — Research Writing
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Viết hoặc biên tập báo cáo
- **Đầu vào:** Claims khóa; đối tượng; bố cục
- **Đầu ra:** EditorialDraft
- **Quy trình:** Chọn luận điểm; viết đoạn; loại trùng; đối chiếu nguồn; giữ kết luận
- **Phụ thuộc tùy chọn:** S04, S05, S06, S07, S09
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không tự đổi dữ liệu hoặc luận điểm đã khóa
- **Nghiệm thu:** Văn phong đúng; không nhãn Insight; không ghi chú nội bộ
- **Hiệu chỉnh:** CR04, CR05, CR11, CR21, CR22, CR23, CR27
- **Kiểm thử:** RT01, RT02, RT09

## S11 — ASEANSC Design System
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Slide, ảnh, infographic
- **Đầu vào:** Nội dung khóa; dataset; theme; định dạng
- **Đầu ra:** DesignSpec; ArtifactManifest
- **Quy trình:** Chọn profile; bố cục; biểu đồ theo dữ liệu; kiểm render; xuất đúng định dạng
- **Phụ thuộc tùy chọn:** S10, S12, S13, S14
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không trộn CT1; chưa khóa CT2/3 thì ghi giới hạn
- **Nghiệm thu:** Không chồng/tràn; số liệu khớp; ảnh riêng đúng yêu cầu
- **Hiệu chỉnh:** CR21, CR22, CR23, CR24, CR25, CR26, CR41, CR43
- **Kiểm thử:** RT09, RT10, RT19, RT20

## S12 — Private Advisory
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Tin nhắn tư vấn 1-1
- **Đầu vào:** Sự kiện; đối tượng; nguồn; thời điểm
- **Đầu ra:** AdvisoryDraft
- **Quy trình:** Kiểm trạng thái; chắt lọc tác động; viết ngắn; phân biệt nhận định/khuyến nghị
- **Phụ thuộc tùy chọn:** S04, S05, S07, S09, S16
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không biến thành báo cáo dài; không dùng nguồn bị loại
- **Nghiệm thu:** Thông tin đúng thời điểm; có hàm ý; nguồn phù hợp
- **Hiệu chỉnh:** CR01, CR08, CR11, CR21
- **Kiểm thử:** RT05

## S13 — Financial Script
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Livestream, MC, video
- **Đầu vào:** Chủ đề; vai; thời lượng; dữ kiện; mẫu cũ
- **Đầu ra:** ScriptDraft
- **Quy trình:** Mở đầu khái quát; chuyển số liệu thành văn nói; chuyển tiếp; Q&A tự nhiên
- **Phụ thuộc tùy chọn:** S04, S10, S16
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không bê nguyên kịch bản; không cố định tên khách mời
- **Nghiệm thu:** Không bật mí; không lặp tên; câu hỏi như bình luận
- **Hiệu chỉnh:** CR21, CR22, CR27, CR28, CR29, CR30
- **Kiểm thử:** RT11, RT12

## S14 — Workshop & Quiz
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Đào tạo, workshop, quiz
- **Đầu vào:** Đối tượng; mục tiêu; tài liệu; công thức
- **Đầu ra:** LearningPack
- **Quy trình:** Giữ tiến độ học; thiết kế tình huống; kiểm đáp án; phân bổ thời lượng
- **Phụ thuộc tùy chọn:** S13
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không bịa công thức thưởng hay trộn lộ trình
- **Nghiệm thu:** Đáp án tái tính được; tình huống phù hợp
- **Hiệu chỉnh:** CR24, CR28, CR29, CR30, CR39, CR40
- **Kiểm thử:** RT17, RT18

## S15 — Stock Screening & Portfolio
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Lọc cổ phiếu, danh mục
- **Đầu vào:** Universe; cutoff; điều kiện; loại trừ; dữ liệu
- **Đầu ra:** ScreenResult; PortfolioSpec
- **Quy trình:** Khóa bộ lọc; chuẩn chỉ tiêu; xử lý thiếu; lọc; ghi loại trừ; phân loại
- **Phụ thuộc tùy chọn:** S05, S07, S18
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không tự nới; không bịa tỷ trọng/hiệu suất
- **Nghiệm thu:** Từng mã đạt tất cả điều kiện; kết quả rỗng hợp lệ
- **Hiệu chỉnh:** CR01, CR08, CR31, CR32, CR33
- **Kiểm thử:** RT13

## S16 — Market Monitor & Calendar
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Diễn biến phiên, lịch sự kiện
- **Đầu vào:** Ngày; phiên; nguồn; phạm vi
- **Đầu ra:** MarketSnapshot; EventCalendar
- **Quy trình:** Kiểm thời điểm; chuẩn phiên; dòng tiền; sự kiện; đối soát lịch
- **Phụ thuộc tùy chọn:** Không có
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không suy nguyên nhân giá nếu thiếu bằng chứng; không nhập ngày dự kiến thành xác nhận
- **Nghiệm thu:** Dữ liệu đúng phiên; ngày GDKHQ khác ngày ĐKCC; nguồn sự kiện
- **Hiệu chỉnh:** CR01, CR07, CR08
- **Kiểm thử:** Không có

## S17 — Quant Code Engineering
- **Vai trò:** Chuyên môn
- **Kích hoạt:** Viết/sửa/hợp nhất code
- **Đầu vào:** Core; patch; môi trường; hợp đồng I/O
- **Đầu ra:** CodeArtifact; TestReport
- **Quy trình:** Diff phạm vi; giữ core; cấu hình bí mật; kiểm cú pháp/đơn vị/tích hợp khả dụng
- **Phụ thuộc tùy chọn:** Không có
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không tự đổi ngưỡng; không ghi bí mật; không nhận offline là live
- **Nghiệm thu:** Diff và test có bằng chứng; chức năng ngoài phạm vi được bảo toàn
- **Hiệu chỉnh:** CR34, CR35, CR36, CR37
- **Kiểm thử:** RT14, RT15

## S18 — Quant Model Validation
- **Vai trò:** Kiểm soát nghiệp vụ
- **Kích hoạt:** Backtest, kiểm định chiến lược
- **Đầu vào:** Dữ liệu; model; baseline; phí; split
- **Đầu ra:** ValidationReport
- **Quy trình:** Kiểm leakage; so cùng điều kiện; ngoài mẫu; NAV/drawdown/số lệnh/win rate; độ nhạy
- **Phụ thuộc tùy chọn:** S17
- **Nền bắt buộc:** S01, S02
- **Ngoại lệ / ranh giới:** Không tự thay chiến lược hoặc tối ưu mỗi win rate
- **Nghiệm thu:** Có kết quả tái lập; ghi giới hạn và đánh đổi
- **Hiệu chỉnh:** CR36, CR37, CR38
- **Kiểm thử:** RT15, RT16
