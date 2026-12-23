# A3. Kiểm định và khoảng tin cậy

!!! abstract "Mục tiêu bài học"
    - Phát biểu đúng ý nghĩa của p-value, và biết nó không phải xác suất nào.
    - Dùng khoảng tin cậy để ra quyết định thay cho nhãn "có ý nghĩa" và "không có ý nghĩa".
    - Phân biệt "không thấy hiệu ứng" với "đã chứng minh không có hiệu ứng".

!!! predict "Dự đoán trước khi đọc"
    Kết quả: p = 0.04. Chọn phát biểu đúng:

    1. Xác suất phiên bản B không có tác dụng là 4%.
    2. Xác suất kết quả này do may rủi là 4%.
    3. Nếu B không có tác dụng, xác suất thấy chênh lệch lớn cỡ này trở lên là 4%.

## 1. Kiểm định như một lời hứa về lâu dài

Giả thuyết không $H_0$: hiệu ứng bằng 0. Thống kê $z = (\bar Y_B-\bar Y_A)/\mathrm{SE}$ gần $\mathcal N(0,1)$ khi $H_0$ đúng. p-value là xác suất, **tính trong thế giới $H_0$ đúng**, để $|z|$ lớn bằng hoặc hơn giá trị quan sát. Câu 3 ở trên là câu đúng.

!!! theorem "Mệnh đề A3.1 (p-value phân phối đều)"
    Nếu $H_0$ đúng và thống kê có phân phối liên tục thì p-value có phân phối đều trên $[0,1]$. Do đó $P(p\le\alpha) = \alpha$ với mọi $\alpha$.

??? proof "Chứng minh"
    Gọi $G$ là hàm phân phối của $|z|$ dưới $H_0$. Khi đó $p = 1-G(|z|)$. Vì $G$ liên tục, $G(|z|)$ có phân phối đều trên $[0,1]$, nên $p$ cũng vậy. $\blacksquare$

Hệ quả thực tế: chạy nhiều thí nghiệm A/A thì biểu đồ p-value phải phẳng. Nếu biểu đồ dồn về 0 hoặc về 1, công thức sai số chuẩn đang sai. Đây là phép kiểm tra đầu tiên nên làm với một nền tảng mới.

Có hai loại sai lầm. **Loại I** là báo có hiệu ứng khi không có, xác suất $\alpha$. **Loại II** là bỏ lỡ hiệu ứng có thật, xác suất $\beta$. **Lực kiểm định** là $1-\beta$, phụ thuộc hiệu ứng thật lớn cỡ nào (bài [B2](../b-thiet-ke/02-co-mau.md)).

## 2. Khoảng tin cậy chứa nhiều thông tin hơn

!!! theorem "Mệnh đề A3.2 (đối ngẫu)"
    Khoảng $\hat\tau\pm z_{1-\alpha/2}\mathrm{SE}$ gồm đúng các giá trị $\tau_0$ mà kiểm định hai phía mức $\alpha$ của $H_0:\tau=\tau_0$ **không** bác bỏ. Nếu $\hat\tau\sim\mathcal N(\tau,\mathrm{SE}^2)$ thì khoảng này chứa $\tau$ với xác suất $1-\alpha$.

??? proof "Chứng minh"
    Kiểm định không bác bỏ $\tau_0$ khi $|\hat\tau-\tau_0|\le z_{1-\alpha/2}\mathrm{SE}$, đúng là điều kiện $\tau_0$ nằm trong khoảng. Với $\tau_0=\tau$, xác suất không bác bỏ là $1-\alpha$. $\blacksquare$

Bốn kết quả sau có cùng ngưỡng đáng quan tâm là +1% (ví dụ giả định, số liệu chỉ để minh họa):

| Khoảng tin cậy 95% | p < 0.05? | Diễn giải |
|---|---|---|
| +2% đến +4% | có | Hiệu ứng đáng kể, bằng chứng tốt |
| +0.1% đến +0.3% | có | Có hiệu ứng, nhưng quá nhỏ để đáng làm |
| −0.2% đến +0.2% | không | Loại trừ được hiệu ứng đáng kể |
| −5% đến +9% | không | Chưa biết gì, thiếu dữ liệu |

Hai dòng cuối cùng "không có ý nghĩa thống kê" nhưng dẫn tới quyết định khác nhau hoàn toàn. Dòng ba cho phép dừng ý tưởng. Dòng bốn chỉ nói rằng thí nghiệm quá nhỏ.

```python
import numpy as np
from abfound.sim import users
from abfound.stats import diff_in_means

rng = np.random.default_rng(0)
hits = 0
for _ in range(2000):
    d = users(rng, 1000, effect=0.3)
    low, high = diff_in_means(d.y, d.treated).interval()
    hits += low <= 0.3 <= high
print("tỉ lệ khoảng chứa hiệu ứng thật:", hits / 2000)
```

## 3. Báo cáo cho người không chuyên

| Tránh nói | Có thể nói |
|---|---|
| "Có 96% khả năng B tốt hơn" | "Nếu B không khác A thì hiếm khi thấy chênh lệch cỡ này" |
| "Không có khác biệt" | "Chưa phát hiện khác biệt; dữ liệu vẫn phù hợp với mức từ −1% đến +2%" |
| "p = 0.04 nên triển khai" | "Ước lượng tốt nhất là +1.5%, khoảng hợp lý từ +0.1% đến +2.9%, chi phí vận hành là X" |

## 4. Tại Big Tech

**Kohavi, Deng và Vermeer (2022)**, từng làm việc tại Microsoft, Airbnb và Booking.com, viết hẳn một paper về các hiểu lầm thống kê trong A/B testing. Mục tiêu họ nêu ra là thiết kế nền tảng sao cho **khó dùng sai**, thay vì chỉ trông vào đào tạo. Một khuyến nghị cụ thể: không hiển thị lực kiểm định tính ngược từ kết quả đã quan sát, vì con số này nhiễu và gây hiểu lầm.

**Với công ty nhỏ.** Áp dụng ngay được trong mẫu báo cáo: luôn ghi khoảng tin cậy cạnh ước lượng, và bỏ nhãn "thắng" hoặc "thua" chỉ dựa trên p-value.

## 5. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"p = 0.04 nghĩa là 4% khả năng sai."** Xác suất một kết quả dương là giả còn phụ thuộc tỉ lệ ý tưởng tốt. Bài [A4](04-dang-tin-den-dau.md) tính con số này.
    - **"p = 0.06 nghĩa là gần có ý nghĩa, chạy thêm chút nữa."** Đó là luật dừng phụ thuộc dữ liệu, xem bài [D1](../d-quy-mo-lon/01-xem-giua-chung.md).
    - **"Hai khoảng tin cậy của A và B chồng nhau thì không khác biệt."** Hai khoảng riêng có thể chồng nhau mà hiệu vẫn có ý nghĩa. Hãy xem khoảng tin cậy của **hiệu**.

## 6. Bài tập

1. **(Cơ bản)** $\hat\tau = 1.2$, SE $=0.5$. Tính z, p-value và khoảng tin cậy 95%.
2. **(Trung bình)** A có trung bình $10\pm1.96$, B có $13\pm1.96$ (khoảng 95%). Hai khoảng chồng nhau không? Hiệu có ý nghĩa không?
3. **(Trung bình)** Biểu đồ p-value của 1000 thí nghiệm A/A dồn về gần 1. Sai số chuẩn đang bị ước lượng quá lớn hay quá nhỏ?
4. **(Quyết định)** Khoảng tin cậy là −0.3% đến +2.5%, chi phí triển khai gần bằng 0. Bạn khuyên gì, và cần hỏi thêm điều gì?

Lời giải: [Phần A](../loi-giai/a.md).

Nguồn: [A/B Testing Intuition Busters](https://exp-platform.com/abtestingintuitionbusters/).
