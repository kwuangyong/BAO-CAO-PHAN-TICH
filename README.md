# BAO-CAO-PHAN-TICH

Skill và phương pháp làm báo cáo phân tích tài chính, đúc kết từ công việc
thật. Skill chứa **cách làm** thuần phương pháp; ngoại lệ duy nhất là một bản
mẫu tự động từ dữ liệu công khai ở `examples/`, để người đọc thấy phương pháp
trông ra sao khi chạy thật. Không có báo cáo riêng, mô hình riêng hay dữ liệu
nội bộ của bất kỳ tổ chức nào ở đây.

## [Kho 01 · 31 ảnh và 12 icon](skills/equity-research-infographic/assets/Kho-01/README.md)

Muse tra ảnh và icon trước khi tạo mới. Sao chép nguyên thư mục skill để mang theo kho. Thử từ gốc repo bằng `python3 skills/equity-research-infographic/assets/Kho-01/search.py --ticker VSH "thủy văn"`.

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
   tích cần số thực tế có nguồn, cơ chế và hàm ý ở trên, tối thiểu 2 đồ thị độc lập ở dưới, chia
   50:50, 60:40 hay 70:30 theo trọng lượng thật.
4. **Bìa hòa ảnh trực tiếp vào background** bằng gradient scrim, masking tan
   một phía và khớp màu/ánh sáng — không khung ảnh dán nền, không mép cắt cứng.
   Code cho cả bốn kỹ thuật, kèm kiểm tra mép bằng số, nằm trong template.
5. **Trang tài sản, cấu trúc, quy trình và vị thế đi đủ ba lớp** — ảnh mang
   thông tin (isometric đánh số tại hạng mục, vật thể thật từng nút, ảnh từng
   đơn vị), chuỗi đọc đánh số có bước mặt trái ở cuối, và dải "đọc thế nào /
   ý nghĩa" chạm dòng tài chính cụ thể. Năm mẫu dùng lại được, kèm cách chuyển
   sang ngân hàng và chứng khoán mà không vẽ nhà máy cho ngành không có nhà máy.
6. **Thiết kế V6** — [Hướng dẫn ảnh GPT, màu và bố cục](skills/equity-research-infographic/references/editorial-v6.md).
   Xem [bìa mới và trang dự phóng BSR](examples/bsr-bao-cao-tu-dong/v6/).
   Nền trắng, hạn chế badge, tô xanh và viền bao. Bảng và KPI không thay đồ thị.
7. **Format chung linh hoạt cho mọi báo cáo sau.** Thang typography theo vai
   trò phán xét bằng px hiệu dụng khi xem toàn trang — thân chữ 38 và chú thích
   33 trên canvas 3840, tức 12,7 và 11 px ở 1280×720 — cộng tương phản theo bề
   mặt, ngân sách diện tích/padding/số từ theo loại trang, và quy tắc thu hồi
   khoảng trắng chết rồi biên tập hoặc chia trang thay vì thu nhỏ chữ ép khung.
   Đây là chuẩn đọc và chất lượng chung, không phải template: ngành và loại
   slide vẫn quyết định bố cục, màu và hình.
8. **Design QA + Financial QA** ở 1920 và 1280 px. Nền trắng sạch là chuẩn của
   thân báo cáo — màu nằm ở panel, ảnh quy trình, chart và icon nét mảnh, nên
   QA đo điểm nhấn thay vì đánh rớt tỷ lệ trắng. Cổng chặn chữ là điều kiện
   cứng: PDF chỉ tồn tại khi có 0 lỗi cắt/chồng/tràn/dưới sàn cỡ chữ.

Thứ không đổi ở mọi ngành là kỷ luật số liệu và kỹ thuật vẽ: số thật, tọa độ
bằng code, dự phóng gạch chéo, ảnh AI chỉ làm asset rời không chữ, kiểm tra tận
mắt từng trang.

## Cấu trúc skill

```
skills/equity-research-infographic/
  SKILL.md                            triết lý, kỷ luật số, quy trình, màu, lưới, storytelling
  references/sector-profiles.md       6 ngành x 10 trường + mẫu trống
  references/loai-slide-A-M.md        13 loại slide và các loại phụ
  references/mau-truc-quan-anh-va-luan-diem.md  ảnh + chuỗi đọc + dải ý nghĩa, 5 mẫu
  references/visual-brief-va-bia.md   kỹ thuật hòa bìa, Visual Brief, kỷ luật ảnh
  references/visuals-by-business.md   chọn hình/icon theo mô hình kinh doanh và câu hỏi trang
  references/editorial-v6.md          hướng editorial thử nghiệm, mẫu cột SVG vector
  references/format-chung-linh-hoat.md thang chữ, tương phản, ngân sách trang, QA 1920/1280
  references/qa-checklist.md          12 câu hỏi QA, Financial QA, QA cả deck
  references/brief-mau.md             mẫu brief báo cáo / từng trang / ảnh
  templates/report_common.py          design system dùng chung, gồm hàm bìa và cổng chặn chữ
  templates/editorial.py              hai chuỗi cột SVG vector 2-7 kỳ
```

## Bản mẫu

- [`examples/bsr-bao-cao-tu-dong/`](examples/bsr-bao-cao-tu-dong/) — báo cáo
  tự động từ một mã cổ phiếu (BSR, dữ liệu công khai tới 21/12/2026), bản v7
  31 trang theo format chung linh hoạt và QA ở 1920×1080 cùng 1280×720: mười ba
  trang tiêu biểu hiển thị trực tiếp, mô hình CSV giữ công thức, và ghi chú
  nguồn kèm giới hạn, gồm DCF chưa trừ capex nâng cấp. Đây là bản trình diễn hệ
  thống thiết kế, không phải khuyến nghị đầu tư và không mang thương hiệu của
  tổ chức nào.

## Dùng với Claude Code

```bash
git clone https://github.com/kwuangyong/BAO-CAO-PHAN-TICH.git
mkdir -p ~/.claude/skills
cp -R BAO-CAO-PHAN-TICH/skills/equity-research-infographic ~/.claude/skills/
```

Hoặc để trong dự án: copy thư mục skill vào `.claude/skills/` của repo báo cáo.
Claude Code tự nhận diện qua phần mô tả trong `SKILL.md` khi bạn giao brief
trang báo cáo; muốn chắc chắn thì gọi thẳng tên skill.

Một lưu ý thật: Claude Code mạnh ở viết script và sửa file, nhưng không có sẵn
công cụ tạo ảnh. Ảnh nhà máy, máy móc, sản phẩm cần một API tạo ảnh hoặc một
thư mục asset chuẩn bị sẵn — skill đã quy định ảnh chỉ là asset rời không chữ,
nên thả ảnh vào thư mục là dùng được ngay.
