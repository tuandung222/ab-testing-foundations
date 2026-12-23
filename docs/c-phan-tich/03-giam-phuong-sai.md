# C3. Giảm phương sai

!!! abstract "Mục tiêu bài học"
    - Suy ra CUPED từ bài toán tối ưu một biến.
    - Biết biến nào được phép dùng để điều chỉnh, và chứng minh điều gì xảy ra khi dùng sai.
    - Ước lượng lợi ích trước khi triển khai.

!!! predict "Dự đoán trước khi đọc"
    Tương quan giữa metric tuần trước và metric tuần thí nghiệm là 0.7.

    1. Dùng thông tin này, phương sai giảm được bao nhiêu phần trăm?
    2. Dùng "số lần nhấp nút mới trong thí nghiệm" để điều chỉnh có được không?

## 1. Ý tưởng

Phần lớn khác biệt giữa người với người đã có từ trước: người dùng nhiều tuần trước thường vẫn dùng nhiều tuần này. Khác biệt đó không liên quan tới phiên bản, nhưng vẫn nằm trong sai số chuẩn. Trừ nó đi thì ước lượng ổn định hơn.

Gọi $X$ là metric trước thí nghiệm. Với hằng số $\theta$ bất kỳ, xét $Y^{(\theta)} = Y-\theta(X-E[X])$.

!!! theorem "Định lý C3.1 (CUPED)"
    Giả sử $X$ không chịu ảnh hưởng của phiên bản. Với mọi $\theta$ cố định, hiệu trung bình của $Y^{(\theta)}$ có cùng kỳ vọng với hiệu trung bình của $Y$. Phương sai của $Y^{(\theta)}$ nhỏ nhất khi

    $$
    \theta^* = \frac{\mathrm{Cov}(Y,X)}{\mathrm{Var}(X)},\qquad\text{và khi đó}\qquad
    \mathrm{Var}(Y^{(\theta^*)}) = (1-\rho^2)\,\mathrm{Var}(Y),
    $$

    với $\rho$ là tương quan giữa $Y$ và $X$.

??? tip "Gợi ý"
    Phương sai là hàm bậc hai theo $\theta$.

??? proof "Chứng minh"
    Chia ngẫu nhiên và $X$ có trước phiên bản nên $E[\bar X_B-\bar X_A]=0$. Do đó $E[\bar Y^{(\theta)}_B-\bar Y^{(\theta)}_A] = E[\bar Y_B-\bar Y_A]-\theta\cdot0$.

    $$
    \mathrm{Var}(Y-\theta X) = \mathrm{Var}(Y)-2\theta\,\mathrm{Cov}(Y,X)+\theta^2\mathrm{Var}(X).
    $$

    Đạo hàm bằng 0 tại $\theta^*$. Thay vào: $\mathrm{Var}(Y)-\frac{\mathrm{Cov}(Y,X)^2}{\mathrm{Var}(X)} = \mathrm{Var}(Y)(1-\rho^2)$. $\blacksquare$

Với $\rho=0.7$, phương sai còn 51%, gần như nhân đôi số người dùng mà không tốn thêm lưu lượng. Trong thực tế $\theta$ được ước lượng từ dữ liệu. Với mẫu lớn, ảnh hưởng của bước này không đáng kể.

```python
import numpy as np
from abfound.sim import users
from abfound.stats import cuped, diff_in_means

rng = np.random.default_rng(0)
raw, adjusted = [], []
for _ in range(1000):
    d = users(rng, 2000, effect=0.4, corr=0.7)
    raw.append(diff_in_means(d.y, d.treated))
    adjusted.append(diff_in_means(cuped(d.y, d.pre), d.treated))
for name, r in (("thường", raw), ("CUPED ", adjusted)):
    est, hit = [x.diff for x in r], [x.p_value < 0.05 for x in r]
    print(name, "trung bình", np.mean(est).round(3), "| lực", np.mean(hit).round(2))
```

Hai cách có cùng trung bình 0.4, nhưng lực kiểm định tăng từ khoảng 60% lên khoảng 90%.

## 2. Biến không được dùng

!!! theorem "Mệnh đề C3.2 (điều chỉnh sai biến)"
    Nếu phiên bản làm trung bình của $X$ thay đổi một lượng $\delta_X$, thì ước lượng sau điều chỉnh bị chệch đúng $-\theta\,\delta_X$.

??? proof "Chứng minh"
    $$
    E[\bar Y^{(\theta)}_B-\bar Y^{(\theta)}_A] = \tau-\theta E[\bar X_B-\bar X_A] = \tau-\theta\delta_X.
    $$

    $\blacksquare$

"Số lần nhấp nút mới" là hậu quả của phiên bản B. Điều chỉnh theo nó sẽ xóa đi chính con đường mà B tạo ra tác dụng. Quy tắc an toàn: **chỉ dùng thông tin có trước khi người dùng gặp phiên bản**.

## 3. Thực hành

- **Chọn $X$.** Chính metric đó, đo trong một khoảng thời gian trước thí nghiệm, thường là lựa chọn tốt nhất.
- **Người mới không có dữ liệu cũ.** Gán một giá trị chung và thêm biến đánh dấu "không có dữ liệu". Lợi ích giảm khi tỉ lệ người mới cao.
- **Nhiều biến.** Hồi quy $Y$ theo các biến có trước, rồi thay $\rho^2$ bằng $R^2$. Có thể dùng mô hình học máy, miễn là chỉ học từ dữ liệu có trước.
- **Kiểm tra.** Chạy A/A với đúng quy trình này, xem báo động giả có gần 5% không.

Hệ số nhân lưu lượng là $1/(1-\rho^2)$:

| $\rho$ | 0.2 | 0.5 | 0.7 | 0.9 |
|---|---:|---:|---:|---:|
| Tương đương số người gấp | 1.04 | 1.33 | 1.96 | 5.26 |

Tương quan 0.2 gần như không đáng công triển khai.

## 4. Tại Big Tech

**Bing.** Paper gốc của CUPED (Deng, Xu, Kohavi, Walker, 2013) báo cáo giảm khoảng 50% phương sai trên hệ thống của Bing. Trong thí nghiệm làm chậm 250 mili giây ở bài [B2](../b-thiet-ke/02-co-mau.md), phân tích thường phải đợi hai tuần mới sát ngưỡng, còn CUPED cho kết quả có ý nghĩa ngay từ ngày đầu.

**Nhưng lợi ích không đồng đều.** Một bài viết năm 2022 của Microsoft cho thấy trên một bề mặt sản phẩm, hơn 68% số metric chỉ đạt hệ số nhân từ 1.05 trở xuống. Trên một bề mặt khác, hơn 55% số metric đạt trên 1.2.

**Với công ty nhỏ.** Tính $\rho$ từ dữ liệu cũ trước, việc này mất vài phút. Nếu $\rho^2$ trên 0.2, hãy triển khai. Sản phẩm có người dùng quay lại thường xuyên hưởng lợi nhiều nhất.

## 5. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"CUPED sửa được việc chia nhóm lệch."** Nó giảm nhiễu do may rủi khi chia đúng. Nếu có SRM, dữ liệu vẫn hỏng.
    - **"CUPED làm kết quả đẹp hơn."** Nó làm khoảng tin cậy hẹp hơn. Ước lượng có thể tăng hoặc giảm.
    - **"Thử nhiều biến điều chỉnh rồi chọn cái cho p nhỏ nhất."** Đó là chọn lọc kết quả. Cố định cách điều chỉnh trước.

## 6. Bài tập

1. **(Cơ bản)** Cần 100 000 người khi không điều chỉnh. Với $\rho=0.6$ cần bao nhiêu?
2. **(Trung bình)** Chứng minh $\theta=1$ (so mức thay đổi trước và sau) kém hơn không điều chỉnh khi $\rho<\frac12$, giả sử $\mathrm{Var}(X)=\mathrm{Var}(Y)$.
3. **(Trung bình)** 40% người dùng là người mới, $X$ của họ được gán bằng trung bình. Người cũ có $\rho=0.8$ và mọi người có cùng phương sai và trung bình. Phương sai chung giảm bao nhiêu?
4. **(Quyết định)** Đồng nghiệp muốn điều chỉnh theo "thời gian dùng ứng dụng trong tuần thí nghiệm" vì tương quan 0.95. Bạn nói gì?

Kata đi kèm: `kata_7_cuped`. Lời giải: [Phần C](../loi-giai/c.md).

Nguồn: [Deng và cộng sự (2013)](https://exp-platform.com/cuped/), [Microsoft ExP (2022)](https://www.microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction/).
