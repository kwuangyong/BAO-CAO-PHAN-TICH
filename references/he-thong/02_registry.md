# architecture/02_registry.json

```json
[
  {
    "id": "S01",
    "name": "Research Core V2.2",
    "type": "Nền",
    "trigger": "Mọi nhiệm vụ",
    "inputs": "Yêu cầu; phiên bản chuẩn",
    "outputs": "PolicySnapshot",
    "steps": "Nạp L0–L3; kiểm nguồn và trạng thái rubric; xác định chuẩn áp dụng",
    "optional_upstream": [],
    "exclusion": "Không chấm điểm hay tự phục hồi rubric",
    "acceptance": "Snapshot có nguồn; khóa chứng nhận V2.2 nếu thiếu nguyên văn",
    "cr": [
      "CR01",
      "CR02",
      "CR03",
      "CR04",
      "CR05",
      "CR06",
      "CR07",
      "CR08",
      "CR42"
    ],
    "rt": [
      "RT01",
      "RT02",
      "RT03",
      "RT21"
    ],
    "foundation": [],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S02",
    "name": "Correction & Version Control",
    "type": "Nền",
    "trigger": "Mọi nhiệm vụ hoặc sửa đổi",
    "inputs": "Yêu cầu; lịch sử; snapshot",
    "outputs": "ResolvedRequest; ChangeLog",
    "steps": "Phân phạm vi; so phiên bản; giải xung đột; ghi thay đổi",
    "optional_upstream": [
      "S01"
    ],
    "exclusion": "Không coi bản mới là đã duyệt",
    "acceptance": "Không còn xung đột trọng yếu bị che giấu",
    "cr": [
      "CR02",
      "CR03",
      "CR20",
      "CR26",
      "CR41"
    ],
    "rt": [
      "RT14",
      "RT19"
    ],
    "foundation": [
      "S01"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S03",
    "name": "Quality Gate",
    "type": "Kiểm soát nền",
    "trigger": "Trước giao sản phẩm; tại checkpoint",
    "inputs": "Snapshot; đầu ra; audit; test; phê duyệt",
    "outputs": "GateDecision",
    "steps": "Kiểm G1–G6 áp dụng; phân P0/P1/P2; quyết định trạng thái",
    "optional_upstream": [
      "S01",
      "S02"
    ],
    "exclusion": "Không tự sửa sản phẩm hoặc tự cấp phê duyệt",
    "acceptance": "P0 chặn phát hành; thiếu rubric không chứng nhận",
    "cr": [
      "CR03",
      "CR04",
      "CR05",
      "CR06",
      "CR07",
      "CR08",
      "CR09",
      "CR10",
      "CR42",
      "CR43"
    ],
    "rt": [
      "RT03",
      "RT04",
      "RT15",
      "RT20",
      "RT21"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S04",
    "name": "Research Analysis",
    "type": "Chuyên môn",
    "trigger": "Nghiên cứu tổng hợp không chuyên biệt; xây luận điểm",
    "inputs": "Câu hỏi; bằng chứng; phạm vi",
    "outputs": "ClaimRegister",
    "steps": "Đặt giả thuyết; lập chuỗi nhân quả; đối chứng; loại trùng; kiểm bao phủ",
    "optional_upstream": [],
    "exclusion": "Không thay S05–07 hoặc tự cấp giá mục tiêu",
    "acceptance": "Mỗi luận điểm có nguồn hoặc nhãn suy luận và điều kiện bác bỏ",
    "cr": [
      "CR04",
      "CR05",
      "CR06",
      "CR07",
      "CR08",
      "CR11",
      "CR12",
      "CR20"
    ],
    "rt": [
      "RT01",
      "RT02",
      "RT05"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S05",
    "name": "Equity Research",
    "type": "Chuyên môn",
    "trigger": "Phân tích mã hoặc DN",
    "inputs": "BCTC; giá; cổ phiếu; kỳ; mô hình",
    "outputs": "CompanyModel; ClaimRegister",
    "steps": "Chuẩn hóa BCTC; phân rã doanh thu/biên; CFO; dự phóng; định giá khi đủ",
    "optional_upstream": [
      "S04"
    ],
    "exclusion": "Không công bố EPS/SOTP/RNAV thiếu đầu vào",
    "acceptance": "Đối soát lợi nhuận mẹ, pha loãng, bất thường, dòng tiền",
    "cr": [
      "CR07",
      "CR08",
      "CR11",
      "CR13",
      "CR14"
    ],
    "rt": [
      "RT05",
      "RT06",
      "RT07"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S06",
    "name": "Industry Outlook",
    "type": "Chuyên môn",
    "trigger": "Triển vọng ngành",
    "inputs": "Chuỗi giá trị; cung cầu; DN; kỳ",
    "outputs": "IndustryModel; ClaimRegister",
    "steps": "Phân ngành; driver–KPI–proxy; truyền dẫn; đối chiếu DN; rủi ro",
    "optional_upstream": [
      "S04",
      "S05"
    ],
    "exclusion": "Không cộng gộp DN chồng lấn hoặc đồng nhất mô hình",
    "acceptance": "Tách ngành và DN; dữ liệu có phạm vi; không bịa tăng trưởng",
    "cr": [
      "CR06",
      "CR07",
      "CR08",
      "CR11",
      "CR12",
      "CR13",
      "CR14"
    ],
    "rt": [
      "RT05",
      "RT06"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S07",
    "name": "Macro & Market Forecast",
    "type": "Chuyên môn",
    "trigger": "Vĩ mô, VN-Index, chính sách dài hạn",
    "inputs": "Dữ liệu vĩ mô; EPS; P/E; cutoff",
    "outputs": "MarketModel; ClaimRegister",
    "steps": "Kiểm nguồn; chuẩn EPS; mô hình EPS/P/E; độ nhạy; vùng có điều kiện",
    "optional_upstream": [
      "S04",
      "S05",
      "S06"
    ],
    "exclusion": "Không mặc định mục tiêu cũ hay Bull/Bear",
    "acceptance": "Tách mục tiêu cuối kỳ và dao động; không gán xác suất thiếu cơ sở",
    "cr": [
      "CR07",
      "CR08",
      "CR15",
      "CR16",
      "CR17",
      "CR18",
      "CR19"
    ],
    "rt": [
      "RT06",
      "RT07",
      "RT08"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S08",
    "name": "Research Audit",
    "type": "Kiểm soát nghiệp vụ",
    "trigger": "Audit nghiên cứu hoặc yêu cầu có mô hình trọng yếu",
    "inputs": "Bản khóa; dữ liệu; công thức; claims",
    "outputs": "AuditReport",
    "steps": "Đối chiếu nguồn; tính lại; kiểm logic kế toán; phân lỗi; tái kiểm",
    "optional_upstream": [],
    "exclusion": "Không sửa trực tiếp bản bị kiểm; không giả độc lập con người",
    "acceptance": "Lỗi có vị trí, chứng cứ, mức độ, điều kiện đóng",
    "cr": [
      "CR01",
      "CR03",
      "CR04",
      "CR05",
      "CR06",
      "CR07",
      "CR08",
      "CR09",
      "CR10",
      "CR13",
      "CR14",
      "CR15",
      "CR16",
      "CR17",
      "CR42"
    ],
    "rt": [
      "RT03",
      "RT04",
      "RT05",
      "RT06",
      "RT07",
      "RT21"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S09",
    "name": "Investment Council",
    "type": "Điều phối nghiệp vụ",
    "trigger": "Khuyến nghị hoặc phản biện thesis",
    "inputs": "Claims; model; audit",
    "outputs": "CouncilDecision; RevisionRequest",
    "steps": "Generator đã có; đọc audit; Critic tìm phản chứng; Optimizer đề xuất sửa; chuyển chủ sở hữu",
    "optional_upstream": [
      "S04",
      "S05",
      "S06",
      "S07",
      "S08"
    ],
    "exclusion": "Không thay S08 hoặc S03; không tự tạo số",
    "acceptance": "Luận điểm giữ/sửa/bỏ có lý do; rủi ro và trigger rõ",
    "cr": [
      "CR11",
      "CR12",
      "CR13",
      "CR14",
      "CR15",
      "CR16",
      "CR17",
      "CR18",
      "CR19",
      "CR20"
    ],
    "rt": [
      "RT05",
      "RT06",
      "RT08"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S10",
    "name": "Research Writing",
    "type": "Chuyên môn",
    "trigger": "Viết hoặc biên tập báo cáo",
    "inputs": "Claims khóa; đối tượng; bố cục",
    "outputs": "EditorialDraft",
    "steps": "Chọn luận điểm; viết đoạn; loại trùng; đối chiếu nguồn; giữ kết luận",
    "optional_upstream": [
      "S04",
      "S05",
      "S06",
      "S07",
      "S09"
    ],
    "exclusion": "Không tự đổi dữ liệu hoặc luận điểm đã khóa",
    "acceptance": "Văn phong đúng; không nhãn Insight; không ghi chú nội bộ",
    "cr": [
      "CR04",
      "CR05",
      "CR11",
      "CR21",
      "CR22",
      "CR23",
      "CR27"
    ],
    "rt": [
      "RT01",
      "RT02",
      "RT09"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S11",
    "name": "ASEANSC Design System",
    "type": "Chuyên môn",
    "trigger": "Slide, ảnh, infographic",
    "inputs": "Nội dung khóa; dataset; theme; định dạng",
    "outputs": "DesignSpec; ArtifactManifest",
    "steps": "Chọn profile; bố cục; biểu đồ theo dữ liệu; kiểm render; xuất đúng định dạng",
    "optional_upstream": [
      "S10",
      "S12",
      "S13",
      "S14"
    ],
    "exclusion": "Không trộn CT1; chưa khóa CT2/3 thì ghi giới hạn",
    "acceptance": "Không chồng/tràn; số liệu khớp; ảnh riêng đúng yêu cầu",
    "cr": [
      "CR21",
      "CR22",
      "CR23",
      "CR24",
      "CR25",
      "CR26",
      "CR41",
      "CR43"
    ],
    "rt": [
      "RT09",
      "RT10",
      "RT19",
      "RT20"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S12",
    "name": "Private Advisory",
    "type": "Chuyên môn",
    "trigger": "Tin nhắn tư vấn 1-1",
    "inputs": "Sự kiện; đối tượng; nguồn; thời điểm",
    "outputs": "AdvisoryDraft",
    "steps": "Kiểm trạng thái; chắt lọc tác động; viết ngắn; phân biệt nhận định/khuyến nghị",
    "optional_upstream": [
      "S04",
      "S05",
      "S07",
      "S09",
      "S16"
    ],
    "exclusion": "Không biến thành báo cáo dài; không dùng nguồn bị loại",
    "acceptance": "Thông tin đúng thời điểm; có hàm ý; nguồn phù hợp",
    "cr": [
      "CR01",
      "CR08",
      "CR11",
      "CR21"
    ],
    "rt": [
      "RT05"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S13",
    "name": "Financial Script",
    "type": "Chuyên môn",
    "trigger": "Livestream, MC, video",
    "inputs": "Chủ đề; vai; thời lượng; dữ kiện; mẫu cũ",
    "outputs": "ScriptDraft",
    "steps": "Mở đầu khái quát; chuyển số liệu thành văn nói; chuyển tiếp; Q&A tự nhiên",
    "optional_upstream": [
      "S04",
      "S10",
      "S16"
    ],
    "exclusion": "Không bê nguyên kịch bản; không cố định tên khách mời",
    "acceptance": "Không bật mí; không lặp tên; câu hỏi như bình luận",
    "cr": [
      "CR21",
      "CR22",
      "CR27",
      "CR28",
      "CR29",
      "CR30"
    ],
    "rt": [
      "RT11",
      "RT12"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S14",
    "name": "Workshop & Quiz",
    "type": "Chuyên môn",
    "trigger": "Đào tạo, workshop, quiz",
    "inputs": "Đối tượng; mục tiêu; tài liệu; công thức",
    "outputs": "LearningPack",
    "steps": "Giữ tiến độ học; thiết kế tình huống; kiểm đáp án; phân bổ thời lượng",
    "optional_upstream": [
      "S13"
    ],
    "exclusion": "Không bịa công thức thưởng hay trộn lộ trình",
    "acceptance": "Đáp án tái tính được; tình huống phù hợp",
    "cr": [
      "CR24",
      "CR28",
      "CR29",
      "CR30",
      "CR39",
      "CR40"
    ],
    "rt": [
      "RT17",
      "RT18"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S15",
    "name": "Stock Screening & Portfolio",
    "type": "Chuyên môn",
    "trigger": "Lọc cổ phiếu, danh mục",
    "inputs": "Universe; cutoff; điều kiện; loại trừ; dữ liệu",
    "outputs": "ScreenResult; PortfolioSpec",
    "steps": "Khóa bộ lọc; chuẩn chỉ tiêu; xử lý thiếu; lọc; ghi loại trừ; phân loại",
    "optional_upstream": [
      "S05",
      "S07",
      "S18"
    ],
    "exclusion": "Không tự nới; không bịa tỷ trọng/hiệu suất",
    "acceptance": "Từng mã đạt tất cả điều kiện; kết quả rỗng hợp lệ",
    "cr": [
      "CR01",
      "CR08",
      "CR31",
      "CR32",
      "CR33"
    ],
    "rt": [
      "RT13"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S16",
    "name": "Market Monitor & Calendar",
    "type": "Chuyên môn",
    "trigger": "Diễn biến phiên, lịch sự kiện",
    "inputs": "Ngày; phiên; nguồn; phạm vi",
    "outputs": "MarketSnapshot; EventCalendar",
    "steps": "Kiểm thời điểm; chuẩn phiên; dòng tiền; sự kiện; đối soát lịch",
    "optional_upstream": [],
    "exclusion": "Không suy nguyên nhân giá nếu thiếu bằng chứng; không nhập ngày dự kiến thành xác nhận",
    "acceptance": "Dữ liệu đúng phiên; ngày GDKHQ khác ngày ĐKCC; nguồn sự kiện",
    "cr": [
      "CR01",
      "CR07",
      "CR08"
    ],
    "rt": [],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S17",
    "name": "Quant Code Engineering",
    "type": "Chuyên môn",
    "trigger": "Viết/sửa/hợp nhất code",
    "inputs": "Core; patch; môi trường; hợp đồng I/O",
    "outputs": "CodeArtifact; TestReport",
    "steps": "Diff phạm vi; giữ core; cấu hình bí mật; kiểm cú pháp/đơn vị/tích hợp khả dụng",
    "optional_upstream": [],
    "exclusion": "Không tự đổi ngưỡng; không ghi bí mật; không nhận offline là live",
    "acceptance": "Diff và test có bằng chứng; chức năng ngoài phạm vi được bảo toàn",
    "cr": [
      "CR34",
      "CR35",
      "CR36",
      "CR37"
    ],
    "rt": [
      "RT14",
      "RT15"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  },
  {
    "id": "S18",
    "name": "Quant Model Validation",
    "type": "Kiểm soát nghiệp vụ",
    "trigger": "Backtest, kiểm định chiến lược",
    "inputs": "Dữ liệu; model; baseline; phí; split",
    "outputs": "ValidationReport",
    "steps": "Kiểm leakage; so cùng điều kiện; ngoài mẫu; NAV/drawdown/số lệnh/win rate; độ nhạy",
    "optional_upstream": [
      "S17"
    ],
    "exclusion": "Không tự thay chiến lược hoặc tối ưu mỗi win rate",
    "acceptance": "Có kết quả tái lập; ghi giới hạn và đánh đổi",
    "cr": [
      "CR36",
      "CR37",
      "CR38"
    ],
    "rt": [
      "RT15",
      "RT16"
    ],
    "foundation": [
      "S01",
      "S02"
    ],
    "status": "DESIGN_ONLY"
  }
]
```
