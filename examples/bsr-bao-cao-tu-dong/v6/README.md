# BSR · hai trang thử nghiệm V6

[Đối chiếu V5](../README.md) · [Quy tắc thiết kế](../../../skills/equity-research-infographic/references/editorial-v6.md)

![Bìa BSR với ảnh minh họa GPT](cover.svg)

![Hai đồ thị dự phóng BSR](23.svg)

Trang 23 rút gọn giai đoạn lịch sử để đọc ở 1280 px. Xem [bảng giả định đầy đủ ở V5](../trang-mau/23-du-phong.svg) và [giới hạn dữ liệu](../ghi-chu-nguon-va-gioi-han.md). Đây là bản trình diễn, chưa có rà soát đầu tư độc lập.

Từ thư mục gốc chạy

```sh
python3 skills/equity-research-infographic/templates/editorial.py examples/bsr-bao-cao-tu-dong/v6/23.json /tmp/bsr-23.svg
```

Ảnh bìa do GPT tạo theo mô tả dưới đây, nhúng JPEG bên dưới chữ SVG. Đây là cảnh minh họa ngành.

> Generate a single wide 16:9 editorial photograph for an institutional Vietnamese oil refinery report cover. No text, no lettering, no numbers or logos. Oblique drone view of a plausible, generic coastal oil refinery in central Vietnam at blue hour. Compose for title overlay: left 48 percent is very dark deep ink navy calm open sea and deep navy atmospheric sky with little detail; no objects or highlights on the left. On right, strongly focal luminous copper and amber industrial lights trace multiple intricate tall distillation towers and steel pipes, ivory cylindrical storage tanks and a jetty on the coast, layered hazy Vietnamese mountains in background. Graphic diagonal coastline from lower middle to upper right. Rich but restrained cinematic color grading, fine architectural photography, authentic high detail, no flares, no smoke, no drawing or borders. Generic AI illustration, not an exact depiction of any specific site.
