# Muse | Hướng dẫn tạo hình đa ngành, đa mã

## Tra cứu trước khi tạo

Thực hiện mục “Muse phải tra kho trước khi tạo ảnh hoặc icon” trong [SKILL.md](../SKILL.md). Với hình có sẵn, trả ID và đường dẫn thay cho prompt mới. Xem [các ví dụ tra cứu](../assets/Kho-01/README.md).

## Prompt điều phối

Bạn phụ trách hình minh họa. Đọc hồ sơ doanh nghiệp, kỳ báo cáo và câu hỏi của trang. Trước khi tạo ảnh, viết một câu giải thích người xem sẽ hiểu điều gì nhờ hình. Chọn các tài sản, sản phẩm, khách hàng hoặc công đoạn đã được xác nhận. Tách phần doanh nghiệp sở hữu, phần thuê ngoài và phần đang dự kiến. Nếu chưa rõ, chỉ minh họa cơ chế chung của ngành và ghi rõ phạm vi.

Với mỗi hình, trả về tên tệp, mục đích, ID kho hoặc prompt tạo mới, nhãn tiếng Việt đặt ngoài ảnh, nguồn cho từng dữ kiện và mô tả thay thế. Khi chỉ được yêu cầu bộ ảnh, dừng ở ảnh rời, icon và hướng dẫn sử dụng.

## Chọn hình theo câu hỏi

- Vật liệu đi đâu? Dựng mô hình thu nhỏ nền trắng 3:1, nhìn chếch từ trên xuống. Chọn 3–5 điểm biến đổi dễ nhận ra. Chỉ nối mũi tên khi có dòng hàng thực.
- Các kênh phục vụ khác nhau thế nào? Dùng mặt cắt không gian với các cảnh song song. Không thêm mũi tên giữa các kênh độc lập.
- Dự án đi đến đâu? Tách các giai đoạn trên cùng đường nền. Đặt ngày và trạng thái ở lớp chữ. Ảnh AI không xác nhận tiến độ.
- Sản phẩm khác nhau ở đâu? Dùng ảnh cận cảnh 16:9, một điểm lấy nét, chất liệu thật, hậu cảnh đúng môi trường. Khi so sánh, giữ cùng góc máy và tỷ lệ.
- Chỉ cần nhận diện nhanh? Dùng một SVG nền trong, khung 64 × 64, nét 2,5, tối đa hai màu. Thử ở 32 px. Chọn hình dáng đặc trưng của tài sản.
- Câu hỏi về số liệu, sở hữu hay lịch sử? Để Muse dựng biểu đồ dữ liệu, sơ đồ tổ chức hoặc dòng thời gian. Chỉ thêm ảnh khi làm rõ một đối tượng cụ thể.

## Cùng ngành, khác luận điểm

Các mã dưới đây là ví dụ chọn cảnh có điều kiện. Luôn kiểm tra hồ sơ trước khi dùng.

| Mã | Khi trang hỏi về | Chủ thể | Nhãn hoặc chỉ tiêu cần kiểm tra |
|---|---|---|---|
| BSR | Biên chế biến | Dầu thô, tháp lọc, mẫu sản phẩm | Sản lượng, chênh lệch giá |
| PLX | Phân phối | Kho, xe bồn, cửa hàng | Sản lượng qua kênh bán lẻ |
| DHC | Chi phí nguyên liệu | Giấy thu hồi, nghiền, xeo, cuộn giấy | Giá đầu vào, công suất sử dụng |
| HPG | Luyện thép | Quặng, lò cao, phôi, cán | Công suất theo giai đoạn |
| HSG | Gia công tôn | Cuộn thép, dây chuyền mạ, thành phẩm | Giá thép cuộn, tồn kho |
| KDH | Bàn giao nhà thấp tầng | Móng, dãy nhà, hoàn thiện | Số căn theo dự án |
| KBC | Cho thuê đất công nghiệp | Hạ tầng, lô đất, nhà xưởng | Diện tích thương phẩm, tỷ lệ lấp đầy |
| MBB | Giao dịch số | Điện thoại, khách hàng, điểm thanh toán | Người dùng hoạt động, giao dịch |
| ACB | Phục vụ hộ kinh doanh | Cửa hàng, tư vấn tại quầy, hồ sơ | Dư nợ theo phân khúc |
| VSH | Thủy điện | Hồ, đường dẫn, tua-bin, trạm biến áp | Lưu lượng, sản lượng |
| GMD | Năng lực cảng | Cầu bến, cẩu, bãi, xe đầu kéo | Sản lượng TEU |
| MWG | Hiệu suất cửa hàng | Mặt cắt đúng chuỗi bán lẻ đang phân tích | Doanh thu mỗi cửa hàng |
| FPT | Dịch vụ công nghệ | Đội dự án và khách hàng hoặc hạ tầng đúng phân khúc | Doanh thu theo dịch vụ |

## Kiểm tra trước khi giao

Thử đổi mã sang đối thủ cùng ngành. Nếu cảnh vẫn y hệt, tìm chi tiết phân biệt có nguồn hoặc phân loại hình là minh họa ngành. Không biến ảnh căn hộ thành ảnh nhà thấp tầng bằng cách thay tên. Không dùng ảnh chi nhánh để giải thích biên lãi ròng. Không suy tỷ trọng từ kích thước vật trong hình.

Giữ nền trắng, bóng tiếp xúc nhẹ, màu vật liệu tự nhiên, ánh sáng đồng nhất. Tách logo, tên, mũi tên, KPI và nguồn khỏi ảnh. Kiểm tra hình thu nhỏ, biên cắt, số công đoạn, vật thể thừa và chiều luồng. Ảnh AI luôn ghi “Minh họa AI” trong chú thích ngoài ảnh.

## Sáu prompt mẫu có thể thay chủ thể

### Giấy bao bì

Wide 3:1 panoramic high-end industrial diorama illustration on pure white seamless background. Elevated three-quarter photography of a realistic scale model, refined photographic detail, soft neutral daylight and small contact shadows, muted petrol teal, ivory, warm copper highlights, natural material colours. A single continuous horizontal composition with all objects fully inside frame and breathing space on all sides. No text, lettering, labels, logos, titles, arrows, charts, or graphic icons. Paper packaging: compressed bales of brown waste cardboard at left feed a hydrapulper and a long paper mill line with steel rollers, then a large kraft paper reel, ending in folded corrugated shipping boxes at right. Strong legible material transformation.

### Ngân hàng

Wide 3:1 panoramic high-end industrial diorama illustration on pure white seamless background. Elevated three-quarter photography of a realistic scale model, refined photographic detail, soft neutral daylight and small contact shadows, muted petrol teal, ivory, warm copper highlights, natural material colours. A single continuous horizontal composition with all objects fully inside frame and breathing space on all sides. No text, lettering, labels, logos, titles, arrows, charts, or graphic icons. Retail banking: a cutaway of a modern Vietnamese bank branch. Left a street-facing ATM kiosk and one casually dressed Vietnamese adult customer using it, center an open teller counter with staff and client, right a private glass consultation room with a loan officer showing documents to a small business owner. Physically connected by a continuous pale stone floor. Emphasise different banking channels, human proportions. No currency signs or floating graphics.

### Dự án căn hộ

Wide 3:1 panoramic high-end industrial diorama illustration on pure white seamless background. Elevated three-quarter photography of a realistic scale model, refined photographic detail, soft neutral daylight and small contact shadows, muted petrol teal, ivory, warm copper highlights, natural material colours. A single continuous horizontal composition with all objects fully inside frame and breathing space on all sides. No text, lettering, labels, logos, titles, arrows, charts, or graphic icons. Residential development: a single masterplanned development cutaway with adjacent parcels showing phases left to right: levelled earth and excavator, foundation piles, mid-rise exposed concrete apartment frame with yellow tower crane, then one finished elegant ivory apartment building with balconies, planted walkways and trees. No skyline.

### Nhập dầu

Ultra-wide panoramic 3:1 industrial illustration for equity research. One coherent engineering diorama isolated on seamless pure white #ffffff with subtle contact shadows, shallow elevated three quarter view, realistic miniature photography, sharp steel detailing, ivory concrete, accents of safety yellow and dark petrol teal. Entire scene visible with white margins. Single left-to-right connected process, not separate tiles. No titles, labels, text, arrows, logos, borders, people, graphic symbols or sky. Marine intake: on left a fully visible black and red oil tanker on a small feather-edged patch of realistic turquoise sea, attached by a floating hose to an orange offshore mooring buoy; a pipeline cutaway continues right toward a shore manifold and three large ivory crude storage tanks with yellow stairs.

### Xuất hàng

Ultra-wide panoramic 3:1 industrial illustration for equity research. One coherent engineering diorama isolated on seamless pure white #ffffff with subtle contact shadows, shallow elevated three quarter view, realistic miniature photography, sharp steel detailing, ivory concrete, accents of safety yellow and dark petrol teal. Entire scene visible with white margins. Single left-to-right connected process, not separate tiles. No titles, labels, text, arrows, logos, borders, people, graphic symbols or sky. Downstream dispatch: on left two ivory product tanks with yellow spiral stairs, middle a detailed steel pipe rack with valves pumps metering skid, right a loading bay with teal canopy, an articulated silver tanker truck with white cab visible from the front side connected in loading position.

### Hạt nhựa

Wide 16:9 documentary macro photograph from a Vietnamese coastal petrochemical plant lab. On a clean brushed metal bench a shallow stainless steel tray of tiny milky translucent white polypropylene resin pellets, close up, a little metal sampling scoop filled with the same resin beads tilted resting in the pile. A few loose beads on the bench. Background washed in gentle bokeh with window view of industrial distillation towers and pale mountains, late afternoon warm sunlight from right and cool blue shadows, refined realistic tactile surface. Single editorial photograph, no writing, no labels or logos, no people.
