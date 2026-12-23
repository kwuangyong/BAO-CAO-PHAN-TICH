# Financial Modeling – Simon Benninga  
## Tổng hợp nội dung chính và hàm ý ứng dụng cho Equity Research

## Kết luận nhanh

**Financial Modeling của Simon Benninga là giáo trình “tài chính định lượng triển khai bằng Excel”, không chỉ là sách hướng dẫn dựng mô hình ba báo cáo.** Trọng tâm của sách là chuyển các lý thuyết tài chính—DCF, WACC, danh mục, trái phiếu, quyền chọn, Monte Carlo—thành mô hình tính toán có thể kiểm chứng.

Bản mới nhất là **ấn bản thứ 5**, đồng tác giả với Tal Mofkadi, xuất bản năm 2022, gồm khoảng 1.048 trang. Sách triển khai chủ yếu bằng Excel, đồng thời bổ sung R, Python và tài liệu VBA.

---

# 1. Triết lý xuyên suốt của cuốn sách

Thông điệp cốt lõi có thể tóm gọn như sau:

> **Mô hình tài chính là sự chuyển hóa một quan điểm hoặc lý thuyết tài chính thành hệ thống giả định, công thức và kết quả có thể tính toán.**

Benninga không bắt đầu từ việc “trang trí file Excel”, mà bắt đầu từ:

1. Xác định bài toán tài chính.
2. Viết quan hệ toán học.
3. Chuyển quan hệ đó thành công thức Excel.
4. Kiểm tra kết quả bằng ví dụ, sensitivity hoặc simulation.
5. Diễn giải ý nghĩa kinh tế của kết quả.

Đây là điểm quan trọng đối với equity research: **Excel chỉ là công cụ; chất lượng model nằm ở logic tài chính phía sau công thức.**

---

# 2. Phần I – Corporate Finance: mô hình doanh nghiệp và định giá

Đây là phần liên quan trực tiếp nhất đến phân tích cổ phiếu.

## 2.1. Giá trị thời gian của tiền

Sách bắt đầu với các khái niệm nền tảng:

- Present Value – PV.
- Net Present Value – NPV.
- Internal Rate of Return – IRR.
- Multiple IRR.
- Future Value.
- Niên kim và lịch trả nợ.
- Lãi kép liên tục.
- Chiết khấu dòng tiền theo ngày thực tế.

### Insight quan trọng

IRR không phải lúc nào cũng đáng tin:

- Dòng tiền đổi dấu nhiều lần có thể tạo ra nhiều IRR.
- IRR có thể gây sai lệch khi so sánh các dự án có quy mô hoặc thời điểm dòng tiền khác nhau.
- Trong nhiều trường hợp, **NPV là tiêu chuẩn quyết định kinh tế tốt hơn IRR**.

---

## 2.2. Ba cách tiếp cận Enterprise Value

Sách phân biệt ba góc nhìn về giá trị doanh nghiệp:

1. Giá trị theo số liệu kế toán.
2. Giá trị suy ra từ thị trường.
3. Giá trị hiện tại của dòng tiền tự do tương lai.

Trong equity research, phương pháp thứ ba là trọng tâm:

```text
EV = Σ FCFF_t / (1 + WACC)^t + Terminal Value / (1 + WACC)^n
```

Sau đó:

```text
Equity Value
= EV
- Net Debt
- NCI và nghĩa vụ khác
+ tài sản ngoài hoạt động
```

### Hàm ý

Không được đồng nhất:

- Market capitalization với Enterprise Value.
- Lợi nhuận kế toán với dòng tiền.
- Book value với intrinsic value.

---

## 2.3. WACC và chi phí vốn

Sách trình bày cách xác định:

- Giá trị thị trường của vốn chủ sở hữu.
- Giá trị và chi phí nợ.
- Thuế suất.
- Cost of equity theo CAPM.
- Risk-free rate.
- Equity risk premium.
- Expected market return.
- WACC.

```text
WACC
= E/(D+E) × rE
+ D/(D+E) × rD × (1-T)
```

### Điểm đáng chú ý

Benninga không coi WACC là một con số có thể “lấy sẵn”. Kết quả phụ thuộc vào:

- Beta được ước lượng như thế nào.
- Khoảng thời gian dữ liệu.
- Tần suất lợi suất.
- Market proxy.
- Risk-free rate.
- Cơ cấu vốn hiện tại hay mục tiêu.
- Giá trị thị trường hay giá trị sổ sách.

### Hàm ý cho định giá

Một model DCF có thể rất chi tiết nhưng vẫn sai trọng yếu nếu:

- Cost of equity thiếu cơ sở.
- Beta không được relever/delever phù hợp.
- Cơ cấu vốn dùng trong WACC không nhất quán với forecast.
- WACC không phản ánh rủi ro chu kỳ và quốc gia.

---

## 2.4. Pro forma financial statements và DCF

Sách xây dựng mô hình dự phóng báo cáo tài chính, sau đó chuyển dự phóng thành FCF và định giá doanh nghiệp.

Chuỗi logic chính:

```text
Doanh thu
→ EBIT
→ NOPAT
→ FCF
→ EV
→ Equity Value
```

Trong đó:

```text
FCFF
= EBIT × (1-T)
+ D&A
- CAPEX
- ΔNWC
```

Các nội dung quan trọng gồm:

- Dự phóng báo cáo kết quả kinh doanh.
- Dự phóng bảng cân đối.
- Liên kết dòng tiền.
- Xử lý debt như biến cân đối.
- Cơ cấu vốn mục tiêu.
- ROIC.
- ROE.
- Tax loss carryforwards.
- Lịch trả nợ trong project finance.

### Insight quan trọng

Một model không chỉ cần “cân ba báo cáo”, mà phải giải thích được:

- Tăng trưởng cần bao nhiêu tài sản vận hành.
- Tăng trưởng làm tăng hay tiêu hao vốn lưu động.
- CAPEX duy trì và CAPEX tăng trưởng khác nhau thế nào.
- Doanh nghiệp tài trợ thiếu hụt tiền bằng nợ hay vốn chủ.
- ROIC có cao hơn WACC hay không.

Đây chính là cầu nối giữa **tăng trưởng kế toán** và **tạo giá trị kinh tế**.

---

## 2.5. Leasing

Sách phân tích thuê tài sản dưới góc độ:

- Thuê hay vay để mua.
- Khoản thuê tương đương một khoản nợ như thế nào.
- Giá thuê tối đa bên thuê chấp nhận.
- Giá thuê tối thiểu bên cho thuê yêu cầu.
- Giá trị còn lại của tài sản.
- Leveraged leasing.

### Hàm ý

Đối với equity analyst, lease phải được nhìn như một nguồn tài trợ:

- Ảnh hưởng đến net debt.
- EBITDA.
- EBIT.
- Interest expense.
- ROIC.
- EV/EBITDA.

Việc chỉ đọc số liệu kế toán mà không điều chỉnh nghĩa vụ thuê có thể làm sai lệch so sánh doanh nghiệp.

---

# 3. Phần II – Trái phiếu và đường cong lãi suất

## 3.1. Duration, convexity và immunization

Sách trình bày:

- Macaulay duration.
- Modified duration.
- Convexity.
- Độ nhạy giá trái phiếu với lãi suất.
- Chiến lược miễn nhiễm danh mục trái phiếu.

```text
ΔP/P
≈ -Dmod × Δy
+ 1/2 × Convexity × (Δy)^2
```

### Insight

Duration chỉ là xấp xỉ tuyến tính. Khi lãi suất biến động lớn, convexity trở nên quan trọng.

---

## 3.2. Mô hình hóa term structure

Sách hướng dẫn:

- Bootstrap và định giá theo spot rate.
- Xây dựng đường cong lợi suất.
- Định giá nhiều trái phiếu cùng kỳ hạn.
- Mô hình Nelson–Siegel.

Nelson–Siegel tách đường cong thành các thành phần:

- Level.
- Slope.
- Curvature.

### Hàm ý

Phần này hữu ích cho:

- Chiết khấu dòng tiền theo kỳ hạn.
- Định giá trái phiếu.
- Phân tích lãi suất.
- Xây dựng proxy cho cost of debt và risk-free rate.

---

## 3.3. Expected return có điều chỉnh default

Sách đưa thêm:

- Xác suất chuyển hạng tín nhiệm.
- Xác suất vỡ nợ.
- Recovery.
- Transition matrix.
- Expected return đa kỳ.
- Bond beta.

### Insight

**Yield không đồng nghĩa với expected return.**

Một trái phiếu có yield cao có thể có expected return thấp nếu:

- Default probability lớn.
- Recovery thấp.
- Downgrade risk cao.

---

# 4. Phần III – Portfolio Theory

## 4.1. Mean–variance framework

Sách xây dựng:

- Lợi suất kỳ vọng.
- Phương sai.
- Hiệp phương sai.
- Tương quan.
- Rủi ro danh mục nhiều tài sản.

```text
E(Rp) = w'μ
```

```text
σp² = w'Σw
```

Từ đó xây dựng:

- Efficient frontier.
- Global Minimum Variance Portfolio.
- Tangency portfolio.
- Capital Market Line.
- Danh mục có và không cho phép short selling.

### Insight

Rủi ro danh mục không phải tổng rủi ro từng cổ phiếu. Nó phụ thuộc vào:

- Tỷ trọng.
- Volatility.
- Correlation.
- Covariance structure.

---

## 4.2. Ước lượng ma trận covariance

Sách so sánh:

- Sample covariance.
- Single-index model.
- Constant correlation.
- Shrinkage.
- Thông tin từ quyền chọn.

### Insight quan trọng

MVO rất nhạy với sai số đầu vào, đặc biệt là:

- Expected return.
- Covariance matrix.
- Correlation regime.

Sample covariance có thể:

- Nhiễu.
- Không ổn định.
- Làm tỷ trọng tối ưu cực đoan.
- Overfit lịch sử.

Shrinkage giúp kéo các ước lượng nhiễu về một cấu trúc ổn định hơn.

### Hàm ý cho production model

Không nên dùng MVO thuần túy nếu chưa có:

- Weight bounds.
- Sector constraints.
- Turnover control.
- Covariance shrinkage.
- Out-of-sample test.
- Regime stress test.

---

## 4.3. Beta và CAPM

Sách hướng dẫn:

- Regression beta.
- Security Market Line.
- Kiểm định CAPM.
- Vấn đề market portfolio không quan sát được.
- Giới hạn thực nghiệm của CAPM.

### Quan điểm

CAPM hữu ích như một framework, nhưng không nên được coi là chân lý tuyệt đối.

### Hàm ý

Beta có thể dùng cho:

- Cost of equity.
- Risk attribution.
- Relative risk.

Nhưng không nên dùng beta đơn lẻ để kết luận:

- Cổ phiếu rủi ro thấp.
- Cổ phiếu có alpha.
- Cổ phiếu phòng thủ.

---

## 4.4. Event study

Quy trình:

1. Xác định ngày sự kiện.
2. Chọn estimation window.
3. Ước lượng expected return.
4. Tính abnormal return.
5. Cộng dồn thành CAR.
6. Kiểm định ý nghĩa.

Ứng dụng:

- Công bố lợi nhuận.
- M&A.
- Cổ tức.
- Phát hành.
- Thay đổi chính sách.
- Thêm/loại khỏi chỉ số.

### Insight

Event study giúp phân biệt:

- **Sự kiện có narrative hấp dẫn**, và
- **Sự kiện thực sự tạo abnormal return**.

---

## 4.5. Black–Litterman

Black–Litterman kết hợp:

- Expected return hàm ý từ thị trường.
- Quan điểm chủ quan của nhà đầu tư.
- Mức độ tin cậy đối với từng quan điểm.

### Insight

Không thay thế dữ liệu bằng quan điểm, mà cập nhật phân phối kỳ vọng dựa trên quan điểm và confidence.

---

# 5. Phần IV – Quyền chọn và Real Options

## 5.1. Payoff, arbitrage và chiến lược quyền chọn

Sách trình bày:

- Call, put.
- Long, short.
- Payoff và profit.
- Put–call parity.
- Arbitrage.
- Các chiến lược kết hợp cổ phiếu và quyền chọn.

---

## 5.2. Binomial model

Nội dung gồm:

- One-period và multi-period tree.
- Risk-neutral probability.
- State prices.
- American option.
- Early exercise.
- Employee stock options.
- Nonstandard options.

Ưu điểm của binomial:

- Trực quan.
- Linh hoạt.
- Xử lý early exercise.
- Dễ triển khai bằng Excel hoặc code.

---

## 5.3. Black–Scholes và implied volatility

Sách triển khai:

- Công thức Black–Scholes.
- Volatility lịch sử.
- Implied volatility.
- Điều chỉnh cổ tức.
- Black model cho bond option.
- Định giá risky debt.
- Structured securities.

### Insight

Implied volatility không phải dự báo chắc chắn về volatility tương lai; đó là volatility làm cho giá mô hình khớp với giá thị trường.

---

## 5.4. Greeks và hedging

Bao gồm:

- Delta.
- Gamma.
- Vega.
- Theta.
- Rho.
- Greeks cấp hai và cấp ba.
- Delta hedging.
- Greek-neutral portfolio.

### Hàm ý rộng hơn

Greeks là một hệ thống sensitivity:

```text
Giá trị = f(giá tài sản, σ, t, r, ...)
```

Tư duy này có thể áp dụng vào equity valuation:

- Delta với tăng trưởng doanh thu.
- Gamma với thay đổi biên lợi nhuận.
- Vega với bất định.
- Theta với thời gian thực hiện dự án.

---

## 5.5. Real Options

Real options mở rộng định giá dự án khi ban lãnh đạo có quyền:

- Mở rộng.
- Trì hoãn.
- Thu hẹp.
- Dừng dự án.
- Từ bỏ dự án.

### Insight cho định giá cổ phiếu

DCF tĩnh có thể định giá thấp doanh nghiệp sở hữu:

- Quỹ đất chưa triển khai.
- Mỏ chưa khai thác.
- Công suất dự phòng.
- Nền tảng có khả năng mở rộng.
- Dự án R&D theo nhiều giai đoạn.

Tuy nhiên, real option chỉ có giá trị khi doanh nghiệp thực sự có:

- Quyền lựa chọn.
- Khả năng trì hoãn hoặc điều chỉnh.
- Nguồn lực tài chính để thực hiện.
- Quyền pháp lý hoặc kinh tế rõ ràng.

Không nên dùng “optionality” như một phần bù định giá tùy ý.

---

# 6. Phần V – Monte Carlo và quản trị rủi ro

## 6.1. Sinh biến ngẫu nhiên và correlation

Sách hướng dẫn:

- Uniform random number.
- Normal random number.
- Scaling distribution.
- Correlated random variables.
- Cholesky decomposition.
- Multivariate simulation.

```text
Σ = LL'
```

Có thể tạo vector biến tương quan:

```text
X = μ + LZ
```

Trong đó `Z` là vector chuẩn độc lập.

### Hàm ý

Không thể mô phỏng từng biến độc lập khi chúng có liên hệ kinh tế, ví dụ:

- Giá bán và sản lượng.
- Tăng trưởng và biên lợi nhuận.
- Lãi suất và tỷ giá.
- Lợi suất các cổ phiếu cùng ngành.

---

## 6.2. Mô phỏng giá cổ phiếu

Sách sử dụng phân phối lognormal và geometric diffusion:

```text
S(t+Δt)
= S(t) × exp[(μ - 0.5σ²)Δt + σ√Δt × Z]
```

Nội dung gồm:

- Price path.
- Parameter estimation.
- Lognormal distribution.
- Geometric Brownian motion.
- Liên hệ với technical analysis.

---

## 6.3. Monte Carlo cho danh mục

Ứng dụng:

- Một cổ phiếu.
- Danh mục hai cổ phiếu.
- Danh mục nhiều tài sản.
- Thêm tài sản phi rủi ro.
- Kế hoạch tiết kiệm và hưu trí.
- Beta và return.

### Insight

Monte Carlo không dự báo một kết quả. Nó tạo ra **phân phối kết quả**:

- Median return.
- Downside percentile.
- Probability of loss.
- Probability of reaching target.
- Expected shortfall.
- Tail risk.

---

## 6.4. Value at Risk

Sách trình bày ba nhóm VaR:

- Historical.
- Parametric.
- Monte Carlo.

Đồng thời nhấn mạnh backtesting.

### Hạn chế cần nhớ

VaR không cho biết:

- Khi vượt ngưỡng thì lỗ bao nhiêu.
- Tail loss nghiêm trọng thế nào.
- Mô hình có đúng trong khủng hoảng hay không.

Do đó cần bổ sung:

- Expected Shortfall.
- Stress test.
- Scenario analysis.
- Drawdown analysis.

---

## 6.5. Monte Carlo cho định giá quyền chọn

Sách áp dụng mô phỏng cho:

- Plain-vanilla option.
- Asian option.
- Barrier option.
- Basket option.
- Rainbow option.
- Binary option.
- Chooser option.
- Lookback option.

### Insight

Khi payoff phụ thuộc đường đi hoặc nhiều biến, mô phỏng thường thực dụng hơn công thức đóng.

---

# 7. Phần VI–VII – Excel, R, VBA và Python

Các chương kỹ thuật bao gồm:

- One-way và two-way data tables.
- Ma trận.
- Hàm tài chính trong Excel.
- Hàm ngày tháng.
- Hàm thống kê.
- Regression.
- Array formulas.
- Formula auditing.
- Named ranges.
- Excel automation.
- R cơ bản.
- VBA và Python trong tài liệu bổ sung.

## Kỹ năng mô hình hóa quan trọng

### Data Table

Dùng để kiểm tra:

- WACC × terminal growth.
- Giá bán × sản lượng.
- Biên lợi nhuận × tăng trưởng.
- Xác suất × mức thiệt hại.

### Matrix

Là nền tảng của:

- MVO.
- Regression.
- Covariance.
- Cholesky.
- Multi-factor models.

### Formula auditing

Model tốt phải:

- Truy xuất được nguồn đầu vào.
- Không chứa hardcode ẩn trong formula.
- Có kiểm tra logic.
- Có thể tái lập.
- Cho phép người khác review.

---

# 8. Những bài học quan trọng nhất cho Equity Research

## Bài học 1: Model phải bắt đầu từ quan hệ kinh tế

Không nên dự phóng trực tiếp:

- Doanh thu tăng 10%.
- Biên EBIT tăng 100 bps.
- CAPEX bằng 5% doanh thu.

Thay vào đó:

```text
Doanh thu = Volume × ASP
```

```text
Gross Profit
= Revenue
- Volume × Unit Cost
```

```text
Working Capital
= f(Days Receivable, Days Inventory, Days Payable)
```

Đây là cách chuyển business drivers thành model variables.

---

## Bài học 2: Mọi valuation đều là hàm của giả định

```text
Value = f(Growth, Margin, ROIC, WACC, Terminal Value)
```

Do đó, giá mục tiêu không phải “kết quả khách quan tuyệt đối”, mà là kết quả có điều kiện.

Một báo cáo chuyên nghiệp phải nêu rõ:

- Giả định nào là Fact.
- Giả định nào là Inference.
- Giả định nào là Analyst View.
- Biến nào có sensitivity lớn nhất.

---

## Bài học 3: Tăng trưởng chỉ tạo giá trị khi ROIC vượt chi phí vốn

```text
Value Creation ⇔ ROIC > WACC
```

Nếu ROIC thấp hơn WACC:

- Tăng trưởng có thể làm doanh thu và lợi nhuận tăng.
- Nhưng intrinsic value có thể giảm do doanh nghiệp phải tái đầu tư quá nhiều.

Do đó cần phân tích đồng thời:

- Growth.
- Reinvestment.
- Incremental ROIC.
- Cost of capital.

---

## Bài học 4: Không dùng single-point forecast khi bất định lớn

Thay vì chỉ có một target price:

- Base.
- Bull.
- Bear.
- Sensitivity.
- Probability-weighted value.
- Monte Carlo distribution.

```text
Expected Value
= pB × VB
+ pU × VU
+ pD × VD
```

Nhưng xác suất phải có cơ sở; không nên gán tùy ý để hợp thức hóa target price.

---

## Bài học 5: Tối ưu danh mục không thể tách khỏi estimation error

Một mô hình MVO có thể cho lời giải toán học chính xác nhưng kinh tế sai vì:

- Expected return nhiễu.
- Covariance không ổn định.
- Regime thay đổi.
- Tỷ trọng quá tập trung.
- Turnover không thực tế.
- Thanh khoản bị bỏ qua.

Do đó cần đặt optimization sau:

```text
Data Quality
→ Estimation
→ Constraints
→ Optimization
→ OOS Validation
```

---

# 9. Điểm mạnh và hạn chế của cuốn sách

## Điểm mạnh

- Bao phủ rất rộng từ corporate finance đến quantitative finance.
- Công thức đi kèm triển khai thực tế.
- Kết nối lý thuyết với Excel.
- Có case study và bài tập.
- Phần portfolio, covariance và Monte Carlo có giá trị cao.
- Rất tốt để hiểu “tại sao công thức hoạt động”.

## Hạn chế

Đối với analyst chứng khoán Việt Nam, sách chưa tập trung sâu vào:

- Driver-based industry modeling.
- Chuẩn hóa báo cáo VAS/IFRS.
- Bank/insurance valuation chuyên biệt.
- Bất động sản theo từng dự án.
- SOTP tập đoàn đa ngành.
- LBO và M&A model chuyên sâu.
- Chuẩn trình bày model theo investment banking.
- Data cleaning và pipeline dữ liệu production.
- Model governance, version control và audit log.
- Kiểm soát circular reference ở mô hình lớn.

> **Benninga dạy rất tốt nền tảng tài chính–định lượng của model, nhưng chưa phải bộ quy chuẩn đầy đủ để xây dựng một equity model production cho từng ngành.**

---

# 10. Phần nên ưu tiên học cho công việc phân tích cổ phiếu

| Ưu tiên | Nội dung | Ứng dụng |
|---|---|---|
| 1 | Pro forma và DCF | Model doanh nghiệp, target price |
| 2 | WACC và CAPM | Chi phí vốn, sensitivity |
| 3 | ROIC, ROE, FCF | Chất lượng tăng trưởng |
| 4 | Covariance và shrinkage | MVO, quản trị danh mục |
| 5 | Efficient frontier | Phân bổ tỷ trọng |
| 6 | Black–Litterman | Lượng hóa analyst view |
| 7 | Event study | Kiểm chứng catalyst |
| 8 | Monte Carlo và VaR | Risk distribution, stress |
| 9 | Real options | Dự án, quỹ đất, R&D |
| 10 | Trái phiếu và term structure | Lãi suất, credit, cost of debt |

---

# Tóm tắt một câu

**Cuốn sách dạy cách biến lý thuyết tài chính thành mô hình tính toán; giá trị lớn nhất không nằm ở các hàm Excel, mà ở tư duy rằng mọi nhận định đầu tư phải được lượng hóa, kiểm tra độ nhạy và đặt trong điều kiện bất định.**
