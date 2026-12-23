> Nguồn nguyên văn: ASEANSC_Research_AI_Skills_V1.0-RC.zip :: architecture/00_Kien_truc_va_dieu_phoi.md

# ASEANSC Research AI — Architecture V0.3
Ngày khóa 03/12/2026. Bước 3/6. Bản thiết kế ứng viên, không phải Skills đã cài đặt.

## 1. Phân quyền
S01 cung cấp snapshot chính sách; S02 giải quyết phạm vi, hiệu chỉnh và phiên bản; S03 quyết định cửa kiểm soát. S04–07 tạo phân tích, S08 kiểm toán dữ liệu/phương pháp, S09 phản biện thesis và yêu cầu sửa, S10–14 biên tập và sản xuất, S15–18 dữ liệu/code/kiểm định. Bộ điều phối logic không phải Skill thứ 19, cũng không hàm ý runtime tự động đã tồn tại. Không Skill nào tự cấp quyền phát hành. S08 và S18 trả chứng cứ kiểm định, S03 không làm lại toàn bộ audit. S04 cung cấp phương pháp chung và chỉ chạy tác vụ riêng khi có nhu cầu; không bắt buộc gọi riêng khi S05–07 đã có sản phẩm tương thích. S09 không gọi lại S08 vô hạn. Chủ sở hữu sản phẩm thực hiện sửa, bản mới phải tái kiểm.

## 2. Hợp đồng dữ liệu
Mọi vật phẩm có envelope: schema_version, task_id, artifact_id, revision, parent_artifact_ids, owner_skill, created_at, cutoff (null nếu không áp dụng), scope, policy_version, evidence_ids, status, limitations, payload. Không dùng null thay zero, không dùng zero thay null. Từ chối dữ liệu không cùng phạm vi/kỳ nếu chưa có cầu nối. Dữ liệu thô chỉ đọc; bản sửa có revision mới. Không chuyển thông tin xác thực trong envelope.

| Kiểu | Trường payload tối thiểu | Người sở hữu / người dùng |
|---|---|---|
| PolicySnapshot | rules, scopes, source_refs, unresolved, rubric_status | S01 / tất cả |
| ResolvedRequest | intent, deliverables, constraints, exclusions, source_policy, conflicts, selected_profiles | S02 / tất cả |
| ChangeLog | old_revision, new_revision, diff, reason, evidence, approval_status | S02 / S03 |
| ClaimRegister | claim_id, proposition, fact_inference_assumption, value_or_null, period, unit, source_locator, causal_chain, counterevidence, falsifier, status | S04–07 / S08–13 |
| CompanyModel / IndustryModel / MarketModel | data_refs, formulas, assumptions, outputs, reconciliation, scenario_conditions, missing_inputs | S05–07 / S08–10,15 |
| AuditReport | audited_revision, issue_id, severity, location, evidence, recomputation, remedy, closure_test, state | S08 / S09,S03 |
| CouncilDecision / RevisionRequest | audited_revision, claim_id, keep_revise_drop, reason, trigger, risk, requested_owner, acceptance_test | S09 / chủ sản phẩm,S03 |
| EditorialDraft / AdvisoryDraft / ScriptDraft / LearningPack | audience, content, claim_refs, format, constraints, unresolved | S10,12,13,14 / S11,S03 |
| DesignSpec / ArtifactManifest | profile_id, template_version, chart_data_refs, file_paths, hashes, render_checks, source_revision | S11 / S03 |
| ScreenResult / PortfolioSpec | universe, asof, exact_filters, formula, missing_policy, exclusions, eligible, rejected, weights_or_null | S15 / S03,18 |
| MarketSnapshot / EventCalendar | market_session, asof, metric_definitions, event_date_type, source, confirmed_or_expected | S16 / S04,12,13 |
| CodeArtifact / TestReport | base_version, diff, environment, interface, test_cases, observed_results, untested, paths | S17 / S18,S03 |
| ValidationReport | baseline, split, point_in_time, costs, metrics, trade_count, NAV, drawdown, leakage_checks, limitations | S18 / S03,15 |
| GateDecision | checked_revision, G1–G6 statuses, blocker_ids, applicability, authorization_evidence, permitted_state | S03 / điều phối |

Mỗi nguồn cần source_id, locator, publication_date hoặc unknown, retrieved_at, period, availability_at, source_tier, verification_status. Không dùng ngày truy xuất để thay ngày công bố. Mọi giá trị có đơn vị, kỳ, phạm vi. Đầu ra thiếu thông tin trọng yếu được đánh dấu PARTIAL/BLOCKED, không tự hoàn thiện bằng suy đoán. Đây là hợp đồng logic đề xuất; chưa có schema validator runtime.

## 3. Điều phối và xử lý ngoại lệ
1. Nạp S01 → S02. Tách mục đích, định dạng, yêu cầu bắt buộc và tham số riêng dự án. Nếu tên CT1 mơ hồ, dùng ngữ cảnh có bằng chứng; nếu không đủ, đánh dấu profile chưa khóa và không nhận là đúng công thức gốc.
2. Chọn tuyến theo đầu ra. Ưu tiên tái sử dụng vật phẩm đã kiểm, cùng cutoff/phạm vi/revision. Các cạnh conditional trong CSV là nguồn đầu vào có thể cần, không phải lệnh bắt buộc gọi mọi Skill. Không tự mở rộng nhiệm vụ.
3. Chạy chuyên môn; kiểm toán theo rủi ro. Nếu cần phản biện thesis, S09 nhận kết quả S08; trả yêu cầu sửa về chủ sở hữu. Vòng sửa là vòng đời revision, không phải vòng phụ thuộc tĩnh. Đề xuất giới hạn 2 vòng tự sửa trong một lần thực thi, sau đó báo lỗi còn mở, không tự hạ tiêu chuẩn.
4. Biên tập và thiết kế chỉ khi được yêu cầu. Thay đổi dữ liệu hoặc luận điểm đã khóa phải quay lại chủ sở hữu; thay đổi trình bày thuần túy kiểm lại G4/G5.
5. S03 chạy cuối và tại checkpoint có rủi ro trọng yếu. G1/G4/G5 luôn xét; G2/G3/G6 xét theo tính áp dụng, ghi lý do N/A. G6 không thay phê duyệt thật. Thiếu rubric gốc chặn nhãn V2.2-certified, không chặn mọi bản nháp hữu ích. P0 nội dung chặn phát hành nội dung ảnh hưởng; có thể giao bản nội bộ nêu giới hạn.

## 4. Tuyến sử dụng mẫu (không phải kiểm thử đã chạy)
| Yêu cầu | Tuyến giữa S01/S02 và S03 |
|---|---|
| Báo cáo BCM chuyên sâu và slide | S05 → S08 → S09 → S10 → S11 |
| Triển vọng ngành 2027 | S06 (S05 nếu cần) → S08 → S09 → S10 → S11 nếu yêu cầu |
| VN-Index 2027 | S07 (S05/S06 nếu cần) → S08 → S09 → S10 |
| Tư vấn Fed | S12, bổ sung S07/S16 nếu cần dữ liệu; không mặc định sản xuất báo cáo |
| Livestream | S13, tái sử dụng dữ liệu S16/S04 nếu có; S11 chỉ khi cần slide |
| Quiz workshop | S14; kiểm phép tính, S13 khi cần kịch bản |
| Lọc cổ tức | S15; không tự chuyển sang khuyến nghị mua |
| Hợp nhất V300/V251 | S17; S18 chỉ khi cần đánh giá chiến lược |
| Kiểm toán báo cáo có sẵn | S08; không tự viết lại nếu không được yêu cầu |
| Chỉnh bố cục slide | S11; giữ nội dung gốc |

## 5. Cây thư mục dự kiến Bước 4 (chưa tạo Skills)
```text
aseansc-research-ai/
  manifest.json
  routing/
    routes.json
    contracts/
  shared/
    foundation/  # snapshot V0.2 và cập nhật có nguồn
    corrections/ # CR, M, RT
    evidence/    # chỉ mục, không sao chép bí mật
    profiles/    # CT1-WORKSHOP, CT1-BCM, CT2-TED, CT3-TED
  skills/
    s01-research-core/ ... s18-quant-model-validation/
      SKILL.md
      references/  # chỉ tài liệu chuyên môn cần riêng
  tests/
    fixtures/
    expected/
    results/
  CHANGELOG.md
```
Không giả định nền tảng hỗ trợ nạp shared tự động; Bước 4 phải kiểm tra định dạng và cơ chế tham chiếu thực tế, hoặc đóng gói tham chiếu có kiểm soát phiên bản. Không đưa các tài liệu khách hàng/credential vào gói mặc định.

## 6. Trạng thái và thẩm quyền
DRAFT → INTERNAL_CANDIDATE → AUDITED (có điều kiện) → APPROVAL_PENDING → RELEASE_AUTHORIZED. BLOCKED/PARTIAL có thể xuất hiện ở mọi bước. Không đổi trạng thái nếu chưa có evidence. Không đánh đồng kiểm thử cấu trúc với nghiệp vụ. Chấm V2.2 chỉ khi có rubric gốc, phương pháp N/A được xác minh và đủ chứng cứ; ngưỡng 9/8,5/8 và không blocker được giữ nguyên.
