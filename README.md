# RESEARCH-ANALYSIS

Skill và phương pháp làm báo cáo phân tích tài chính, đúc kết từ công
việc thật. Repo này chứa **cách làm**, không chứa số liệu mô hình, file
báo cáo hay dữ liệu của bất kỳ doanh nghiệp nào.

## Skill

- [`skills/equity-research-infographic/`](skills/equity-research-infographic/)
  — báo cáo phân tích cổ phiếu, ngành và vĩ mô dạng infographic cho nhà
  đầu tư tổ chức.

Ý tưởng trung tâm là linh hoạt có hệ thống, không áp một template cho
tất cả. Hệ màu và phong cách suy ra theo ngành, bối cảnh vĩ mô và thương
hiệu của từng báo cáo; cách trình bày suy ra theo chức năng của từng
slide và cấu trúc dữ liệu của nó. Bìa thì ảnh lớn và rất ít chữ, cơ cấu
công ty thì organization chart, lịch sử thì timeline có trục thời gian
thật, chuỗi giá trị thì sơ đồ luồng, còn slide phân tích mặc định là
phần phân tích ở trên với hai đồ thị trả lời hai mặt khác nhau của cùng
một câu hỏi. Thứ không đổi là kỷ luật số liệu và kỹ thuật vẽ bằng code.

## Dùng với Claude Code

```bash
git clone https://github.com/kwuangyong/RESEARCH-ANALYSIS.git
mkdir -p ~/.claude/skills
cp -R RESEARCH-ANALYSIS/skills/equity-research-infographic ~/.claude/skills/
```

Hoặc để trong dự án: copy thư mục skill vào `.claude/skills/` của repo
báo cáo. Claude Code tự nhận diện qua phần mô tả trong `SKILL.md` khi
bạn giao brief trang báo cáo; muốn chắc chắn thì gọi thẳng tên skill.
Mẫu brief từng trang nằm ở `references/brief-mau.md` trong skill.

Một lưu ý thật: Claude Code mạnh ở viết script và sửa file, nhưng không
có sẵn công cụ tạo ảnh. Ảnh nhà máy, máy móc, sản phẩm cần một API tạo
ảnh hoặc một thư mục asset chuẩn bị sẵn — skill đã quy định ảnh chỉ là
asset rời không chữ, nên thả ảnh vào thư mục là dùng được ngay.
