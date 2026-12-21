# RESEARCH-ANALYSIS

Skill và phương pháp làm báo cáo phân tích tài chính, đúc kết từ công việc
thật. Repo này chứa **cách làm**, không chứa số liệu mô hình, file báo cáo hay
dữ liệu của bất kỳ doanh nghiệp nào.

## Skill

- [`skills/equity-research-infographic/`](skills/equity-research-infographic/)
  — Adaptive Institutional Equity Research Design System: báo cáo phân tích cổ
  phiếu, ngành và vĩ mô dạng infographic cho nhà đầu tư tổ chức.

Ý tưởng trung tâm là *content determines design*. Đây không phải bộ template;
nó là cách ra quyết định thiết kế, để hai báo cáo khác ngành trông khác nhau
một cách có lý do và hai slide kề nhau không giống nhau nếu câu hỏi của chúng
khác nhau.

Quy trình mà skill ép agent đi qua:

1. **Sector Profile trước mỗi báo cáo** — mô hình kinh doanh, chuỗi giá trị,
   nguồn doanh thu, nhóm chi phí, KPI vận hành, đòn bẩy tăng trưởng, rủi ro
   đặc thù, phương pháp định giá, hệ hình ảnh, biểu đồ ưu tiên. Có sẵn sáu
   ngành: giấy/bao bì, ngân hàng, điện, bất động sản, lọc dầu/năng lượng,
   chứng khoán. Không ép cùng hệ KPI cho mọi ngành.
2. **Slide Plan và Visual Design Plan**, rồi **tám câu hỏi trước mỗi slide**:
   mục đích, điều người đọc cần hiểu đầu tiên, luận điểm, dữ liệu chứng minh,
   quan hệ giữa dữ liệu, hình phù hợp nhất, bố cục tối ưu, liên kết trang
   trước/sau. Không mặc định hai cột bằng nhau.
3. **Mười ba loại slide A–M**, từ bìa và tóm tắt quyết định tới chuỗi giá trị,
   dự án, định giá và theo dõi rủi ro. Lịch sử bắt buộc timeline, cơ cấu bắt
   buộc org chart, mô hình kinh doanh bắt buộc sơ đồ quy trình; trang phân
   tích chuẩn là phân tích ở trên với hai vùng bằng chứng bổ trợ ở dưới, chia
   50:50, 60:40 hay 70:30 theo trọng lượng thật.
4. **Bìa hòa ảnh trực tiếp vào background** bằng gradient scrim, masking tan
   một phía và khớp màu/ánh sáng — không khung ảnh dán nền, không mép cắt cứng.
   Code cho cả bốn kỹ thuật, kèm kiểm tra mép bằng số, nằm trong template.
5. **Design QA + Financial QA từng slide, rồi QA cả deck bằng contact sheet**,
   vì khuôn lặp lại ba mươi trang là lỗi không nhìn thấy được khi xem từng
   trang.

Thứ không đổi ở mọi ngành là kỷ luật số liệu và kỹ thuật vẽ: số thật, tọa độ
bằng code, dự phóng gạch chéo, ảnh AI chỉ làm asset rời không chữ, kiểm tra tận
mắt từng trang.

## Cấu trúc skill

```
skills/equity-research-infographic/
  SKILL.md                            triết lý, kỷ luật số, quy trình, màu, lưới, storytelling
  references/sector-profiles.md       6 ngành x 10 trường + mẫu trống
  references/loai-slide-A-M.md        13 loại slide và các loại phụ
  references/visual-brief-va-bia.md   kỹ thuật hòa bìa, Visual Brief, kỷ luật ảnh
  references/qa-checklist.md          11 câu hỏi QA, Financial QA, QA cả deck
  references/brief-mau.md             mẫu brief báo cáo / từng trang / ảnh
  templates/report_common.py          design system dùng chung, gồm hàm bìa
```

## Dùng với Claude Code

```bash
git clone https://github.com/kwuangyong/RESEARCH-ANALYSIS.git
mkdir -p ~/.claude/skills
cp -R RESEARCH-ANALYSIS/skills/equity-research-infographic ~/.claude/skills/
```

Hoặc để trong dự án: copy thư mục skill vào `.claude/skills/` của repo báo cáo.
Claude Code tự nhận diện qua phần mô tả trong `SKILL.md` khi bạn giao brief
trang báo cáo; muốn chắc chắn thì gọi thẳng tên skill.

Một lưu ý thật: Claude Code mạnh ở viết script và sửa file, nhưng không có sẵn
công cụ tạo ảnh. Ảnh nhà máy, máy móc, sản phẩm cần một API tạo ảnh hoặc một
thư mục asset chuẩn bị sẵn — skill đã quy định ảnh chỉ là asset rời không chữ,
nên thả ảnh vào thư mục là dùng được ngay.
