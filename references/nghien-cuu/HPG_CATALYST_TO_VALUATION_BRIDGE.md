# HPG – CATALYST TO VALUATION BRIDGE
## Kết nối Model → Catalyst → Financial Impact → Valuation → Report

---

## 1. Kết luận nhanh

> **Investment question → Business model → Financial model → Valuation → Report/Slide → Feedback → Model cập nhật**

Model phải hoàn thiện trước khi chốt Report/Slide. Report phải phản ánh những gì Model đã lượng hóa.

Mỗi luận điểm đầu tư cần đi qua:

> **Catalyst → Operational driver → Financial line item → Earnings/FCFF impact → Valuation impact → Report wording**

---

## 2. Kết quả định giá HPG theo từng case

| Case | Biên gộp 2026F | Core NPAT 2026F | TP |
|---|---:|---:|---:|
| Bear | 15,3% | 19.558 tỷ | **25.800 đồng/cp** |
| Base | 16,3% | 21.374 tỷ | **28.900 đồng/cp** |
| Bull | 17,3% | 23.190 tỷ | **31.800 đồng/cp** |

- Base case yêu cầu biên gộp Q2–Q4 khoảng **16,5%**.
- Bull case yêu cầu biên gộp Q2–Q4 khoảng **17,8%**.
- TP chính thức đề xuất: **28.900 đồng/cp**.

---

## 3. Catalyst-to-Valuation Bridge

| Catalyst | Shock độc lập | Core NPAT impact | TP impact |
|---|---:|---:|---:|
| HRC bán thêm | +100 nghìn tấn | +214 tỷ | **+354 đồng/cp** |
| Thép xây dựng bán thêm | +100 nghìn tấn | +213 tỷ | **+352 đồng/cp** |
| Giá HRC | +10 USD/tấn | +1.282 tỷ | **+2.117 đồng/cp** |
| Biên gộp | +0,5 điểm % | +912 tỷ | **+1.506 đồng/cp** |
| SG&A/doanh thu | giảm 0,1 điểm % | +182 tỷ | **+301 đồng/cp** |
| Core NPAT | +1.000 tỷ | +1.000 tỷ | **+1.652 đồng/cp** |
| Core P/E | +1,0x | — | **+759 đồng/cp** |
| One-off Phố Nối | 4.228 tỷ sau thuế | Không thuộc core | **+501 đồng/cp một lần** |

> Đây là sensitivity độc lập. Không cộng cơ học tất cả các tác động vì nhiều driver có quan hệ chồng lấn.

---

## 4. Sensitivity nguyên liệu

### Quặng sắt
- Shock: **+10 USD/tấn**
- Tác động cơ học ước tính: **TP -7.876 đồng/cp** trước price pass-through, hedge và inventory lag.

### Than cốc
- Shock: **+10 USD/tấn**
- Tác động cơ học ước tính: **TP -3.723 đồng/cp** trước price pass-through, hedge và inventory lag.

### Hàm ý
Không nên viết “giá quặng giảm là catalyst tích cực”. Cần phân tích:

> **Net steel spread = ASP thép/HRC – basket nguyên liệu**

---

## 5. Revenue Engine

Không hardcode doanh thu tổng.

```text
Revenue
= Thép xây dựng
+ HRC
+ Ống thép
+ Tôn mạ
+ Nông nghiệp
+ Bất động sản
```

Mỗi dòng sản phẩm:

```text
Revenue sản phẩm = Volume × ASP
```

Driver bắt buộc:
- Công suất thiết kế.
- Utilization rate.
- Sản lượng sản xuất.
- Sản lượng bán.
- ASP.
- Tỷ trọng nội địa/xuất khẩu.
- Tỷ giá nếu giá bán neo USD.

---

## 6. COGS Engine

Không hardcode biên gộp trong model chính.

```text
COGS
= Quặng sắt
+ Than cốc
+ Phế liệu
+ Điện
+ Nhân công
+ Khấu hao
+ Logistics
+ Chi phí khác
```

```text
Gross Margin = (Revenue - COGS) / Revenue
```

Biên gộp nên là output của cost build-up; chỉ dùng như biến sensitivity/kiểm tra.

---

## 7. Earnings Normalization

```text
Reported NPAT = Core NPAT + One-off gain
```

Định giá P/E:

```text
Equity Value
= Core NPAT × Core P/E
+ One-off after-tax value
```

Khoản lãi Phố Nối chỉ được cộng **một lần**, không capitalise bằng P/E.

---

## 8. FCFF chuẩn

```text
FCFF
= EBIT × (1 − Tax rate)
+ D&A
− CAPEX
− ΔNWC
```

Không dùng `NPAT-MI + D&A + after-tax interest` vì dễ làm FCFF lẫn thu nhập tài chính, one-off, minority interest và cấu trúc tài trợ.

---

## 9. Report Traceability

| Nội dung trong Report | Phải phản ánh trong Model |
|---|---|
| Dung Quất 2 tăng sản lượng | Công suất × utilization × volume |
| Thuế CBPG hỗ trợ HRC | HRC ASP, thị phần, sản lượng nội địa |
| Nguyên liệu thuận lợi | Giá quặng, than cốc, định mức tiêu hao |
| Operating leverage | Fixed cost/tấn, depreciation/tấn, SG&A |
| Lợi nhuận tăng | Revenue → GP → EBIT → Core NPAT |
| Catalyst | Earnings impact |
| Catalyst định giá | TP impact |
| Rủi ro | Bear case / sensitivity |
| TP | FCFF + Core P/E + EV/EBITDA |
| One-off | Cộng một lần, không capitalise |

---

## 10. Cách viết luận điểm đầu tư chuẩn

### Luận điểm
**Dung Quất 2 thúc đẩy tăng trưởng sản lượng HRC, nhưng mức mở rộng biên còn phụ thuộc spread nguyên liệu.**

### Driver trong Model
- HRC volume.
- Utilization DQ2.
- HRC ASP.
- Giá quặng.
- Giá than cốc.
- Tỷ giá.
- Inventory lag.

### Earnings Impact
- Revenue impact.
- Gross profit impact.
- EBIT impact.
- Core NPAT impact.

### Valuation Impact
- FCFF impact.
- Core P/E impact.
- TP impact.

### Trigger
- HRC monthly volume.
- HRC ASP.
- Iron ore price.
- Coking coal price.
- Q2/Q3 gross margin.
- Core NPAT quarterly run-rate.

---

## 11. Ví dụ Catalyst: Thuế chống bán phá giá HRC

```text
Thuế CBPG
→ HRC nhập khẩu giảm
→ Giá nội địa/thị phần HPG tăng
→ Volume HRC + ASP tăng
→ Revenue + Gross Profit tăng
→ EBIT + Core NPAT tăng
→ FCFF/P-E tăng
→ TP tăng
```

Không nên dừng ở “Thuế CBPG là catalyst tích cực”.

Phải tiến tới:

> “Trong Base case, thuế CBPG giúp HRC ASP tăng X% và volume nội địa tăng Y%, qua đó nâng EBIT Z tỷ và TP A đồng/cp.”

---

## 12. Tránh Pre-determined Conclusion Bias

Dấu hiệu model bị bias:
- Chọn TP trước rồi reverse-engineer assumptions.
- Đặt biên gộp 17,3% rồi mới tìm lý do.
- Capitalise one-off bằng P/E.
- Dùng toàn bộ tiền mặt như excess cash.
- Chọn multiple cao vì “triển vọng tốt”.
- Chỉ dùng Bull assumptions để viết Base thesis.

Cách kiểm soát:
1. Khóa actuals.
2. Khóa nguồn assumptions.
3. Xây driver độc lập.
4. Chạy model.
5. Chỉ sau đó mới viết thesis/report.

---

## 13. Khi nào dùng phương pháp lượng hóa nào?

### Functional Relationship
Dùng khi có quan hệ trực tiếp:

```text
HRC Revenue = Volume × ASP
```

```text
Iron Ore Cost
= Steel output × Ore consumption/tấn × Ore price × FX
```

### Scenario Analysis
Dùng khi uncertainty cao:
- Thuế CBPG.
- DQ2 ramp-up.
- HRC spread.
- Commodity prices.
- Logistics.
- Tiến độ dự án.

### Comparative Analysis
Dùng cho:
- P/E.
- EV/EBITDA.
- P/B.
- Margin cycle comparison.
- Peer comparison.

### Probability-weighted Valuation
Dùng cho optionality dài hạn:
- Phú Yên.
- Thép ray.
- Dự án mới chưa đủ dữ liệu.

---

## 14. Base / Bull / Bear cho HPG

| Biến số | Bear | Base | Bull |
|---|---:|---:|---:|
| Biên gộp 2026F | 15,3% | 16,3% | 17,3% |
| Core NPAT | 19.558 | 21.374 | 23.190 |
| TP | 25.800 | 28.900 | 31.800 |
| DQ2 utilization | Thấp hơn kế hoạch | Theo kế hoạch | Cao hơn kế hoạch |
| HRC spread | Co hẹp | Ổn định | Mở rộng |
| One-off | Không capitalise | Cộng 1 lần | Cộng 1 lần |
| Multiple | De-rate | Mid-cycle | Re-rate |

---

## 15. Trigger nâng/hạ TP

### Nâng lên Bull
Cần tối thiểu 2/3 điều kiện:
1. Gross margin Q2/Q3 ≥ **16,8–17,0%**.
2. Core NPAT ≥ **6.500 tỷ/quý**.
3. HRC spread cải thiện bền vững, không chỉ nhờ inventory timing.

### Hạ xuống Bear
- Gross margin < **15,5%**.
- HRC ASP giảm mạnh nhưng nguyên liệu chưa giảm tương ứng.
- DQ2 utilization thấp hơn kỳ vọng.
- Core NPAT run-rate thấp hơn **5.000–5.500 tỷ/quý**.
- Chi phí lãi vay/logistics tăng mạnh hơn giả định.

---

## 16. Checklist trước khi phát hành Report

| Check | Yêu cầu |
|---|---|
| Mỗi luận điểm có driver trong Model | Có |
| Mỗi catalyst có earnings impact | Có |
| Mỗi catalyst có TP impact | Có |
| Core và one-off đã tách | Có |
| Base/Bull/Bear cùng cấu trúc | Có |
| TP Report = TP Model | Có |
| Sensitivity đầy đủ | Có |
| Assumptions có nguồn | Có |
| Ngày cập nhật nguồn | Có |
| Không hardcode kết quả | Có |
| Không dùng narrative thay model | Có |

---

## 17. Cấu trúc Report đề xuất

### 1. Investment Snapshot
- Rating.
- TP.
- Upside.
- Base/Bull/Bear.
- Key earnings.
- Key valuation.

### 2. Investment Thesis
Mỗi thesis theo:

> **Luận điểm → Driver → Số liệu → Earnings impact → Valuation impact**

### 3. Driver–KPI–Proxy Map

| Driver | KPI trực tiếp | Proxy | Mapping |
|---|---|---|---|
| DQ2 ramp-up | HRC volume | Monthly production | Revenue |
| HRC pricing | HRC ASP | China HRC / VN domestic HRC | Revenue / GM |
| Raw material | Ore / coal | Benchmark price | COGS |
| Demand | Steel sales | Construction/public investment | Volume |

### 4. Catalyst-to-Valuation Bridge
Phải cho thấy catalyst nào đóng góp bao nhiêu vào TP.

### 5. Base/Bull/Bear
Không chỉ khác multiple; phải khác operating assumptions.

### 6. Risk / Falsification
Rủi ro phải có trigger và impact lên valuation.

---

## 18. Kết luận

```text
Investment Question
→ Business Understanding
→ Driver Map
→ Financial Model
→ Valuation
→ Scenario/Sensitivity
→ Investment Thesis
→ Report/Slide
→ Trigger Monitoring
→ Model Update
```

**Model có trước Report về mặt sản xuất, nhưng Investment Question có trước Model về mặt tư duy.**

Với HPG, Report chỉ nên hoàn thiện sau khi Model đã lượng hóa được:
- Dung Quất 2 đóng góp bao nhiêu volume.
- HRC ASP thay đổi bao nhiêu.
- Quặng/than tác động COGS thế nào.
- Gross margin thay đổi bao nhiêu.
- Core NPAT thay đổi bao nhiêu.
- Catalyst đóng góp bao nhiêu đồng/cp vào TP.
- Nếu catalyst thất bại, Bear TP là bao nhiêu.

---

## 19. Thông điệp đầu tư hiện tại

> **Dung Quất 2 đã xác nhận động lực sản lượng, nhưng dữ liệu Q1/2026 mới xác nhận biên gộp quanh vùng 15,8%, chưa đủ để mặc định Bull case. Base case nên duy trì TP 28.900 đồng/cp; chỉ nâng lên 31.800 đồng/cp khi Q2–Q3 xác nhận gross margin và core earnings cải thiện bền vững.**
