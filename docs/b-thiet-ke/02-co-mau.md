# B2. Cỡ mẫu và MDE

!!! abstract "Mục tiêu bài học"
    - Tự suy ra công thức cỡ mẫu và quy tắc nhẩm $16\sigma^2/\delta^2$.
    - Chuyển câu hỏi "cần bao nhiêu người" thành "với số người đang có, phát hiện được hiệu ứng cỡ nào".
    - Có phương án khi lưu lượng không đủ.

!!! predict "Dự đoán trước khi đọc"
    Tỉ lệ chuyển đổi hiện tại là 5%. Muốn phát hiện mức tăng tương đối 10% (từ 5% lên 5.5%) với lực 80%.

    1. Cần khoảng bao nhiêu người mỗi nhóm: 1 000, 10 000 hay 30 000?
    2. Nếu chỉ muốn phát hiện mức tăng 5%, con số trên nhân lên bao nhiêu?

## 1. Suy ra công thức

Ta cần hai điều cùng lúc: khi không có hiệu ứng thì ít khi báo nhầm, khi có hiệu ứng $\delta$ thì thường phát hiện được.

!!! theorem "Định lý B2.1 (cỡ mẫu)"
    Hai nhóm bằng nhau, độ lệch chuẩn $\sigma$, kiểm định hai phía mức $\alpha$. Để lực kiểm định đạt $1-\beta$ với hiệu ứng $\delta>0$, chọn số người mỗi nhóm

    $$
    n = \frac{2\sigma^2\,(z_{1-\alpha/2}+z_{1-\beta})^2}{\delta^2} .
    $$

    Lực thật lớn hơn $1-\beta$ một lượng không quá $\alpha/2$.

??? tip "Gợi ý"
    Khi hiệu ứng là $\delta$, thống kê z có phân phối $\mathcal N(\delta/\mathrm{SE},1)$ với $\mathrm{SE}=\sigma\sqrt{2/n}$.

??? proof "Chứng minh"
    Bác bỏ ở phía dương khi $z>z_{1-\alpha/2}$. Với $z\sim\mathcal N(\delta/\mathrm{SE},1)$, xác suất này là $\Phi(\delta/\mathrm{SE}-z_{1-\alpha/2})$. Đặt bằng $1-\beta$ được $\delta/\mathrm{SE} = z_{1-\alpha/2}+z_{1-\beta}$. Thay $\mathrm{SE}=\sigma\sqrt{2/n}$ và giải theo $n$. Phần bị bỏ qua là xác suất bác bỏ ở phía âm, không quá $\alpha/2$ vì phân phối đã dịch sang dương. $\blacksquare$

Với $\alpha=5\%$ và lực 80%, $(1.96+0.84)^2\approx7.85$, nên

$$
n\approx\frac{16\,\sigma^2}{\delta^2}\quad\text{mỗi nhóm}.
$$

Với tỉ lệ $p$, $\sigma^2=p(1-p)$. Ở câu dự đoán: $16\times0.05\times0.95/0.005^2\approx 30\,400$ người mỗi nhóm.

!!! theorem "Hệ quả B2.2 (cái giá của độ nhạy)"
    Giảm $\delta$ đi $c$ lần thì cần số người gấp $c^2$ lần. Với số người cố định, giảm phương sai đi một nửa tương đương nhân đôi số người.

??? proof "Chứng minh"
    Đọc trực tiếp từ công thức: $n$ tỉ lệ với $\sigma^2/\delta^2$. $\blacksquare$

Vậy phát hiện mức tăng 5% cần khoảng 120 000 người mỗi nhóm, gấp bốn lần.

![Cỡ mẫu theo mức tăng tương đối cần phát hiện, tỉ lệ nền 5%](../assets/b2-co-mau.svg)

## 2. Hỏi ngược: MDE

Trong thực tế, lưu lượng và thời gian thường đã cố định. Câu hỏi hữu ích hơn là hiệu ứng nhỏ nhất phát hiện được (*minimum detectable effect*):

$$
\mathrm{MDE} = (z_{1-\alpha/2}+z_{1-\beta})\,\sigma\sqrt{2/n}\approx2.8\,\mathrm{SE}.
$$

Sau đó so MDE với mức tăng hợp lý của ý tưởng. Nếu MDE là 15% mà các thí nghiệm trước chỉ tăng 1 đến 3%, thí nghiệm này gần như chắc chắn không cho câu trả lời.

```python
import numpy as np
from abfound.stats import power, sample_size

p = 0.05
sd = np.sqrt(p * (1 - p))
print("tăng 10%:", sample_size(sd, 0.10 * p))
print("tăng 5% :", sample_size(sd, 0.05 * p))
weekly = 4000  # người mỗi nhóm mỗi tuần
for weeks in (1, 2, 4):
    print(weeks, "tuần, MDE tương đối:", f"{2.8 * sd * np.sqrt(2 / (weekly * weeks)) / p:.0%}")
print("lực để thấy mức tăng 3% sau 4 tuần:", f"{power(sd, 0.03 * p, 4 * weekly):.0%}")
```

## 3. Khi không đủ người

Thử theo thứ tự này, vì các cách đầu rẻ hơn:

1. **Đổi metric.** Chọn metric gần hành động hơn và ít nhiễu hơn, nếu nó thật sự liên quan tới mục tiêu.
2. **Giảm phương sai** bằng dữ liệu trước thí nghiệm (bài [C3](../c-phan-tich/03-giam-phuong-sai.md)).
3. **Chỉ phân tích người bị ảnh hưởng.** Nếu thay đổi nằm ở trang thanh toán, chỉ tính người tới trang thanh toán, ở cả hai nhóm.
4. **Thử thay đổi lớn hơn.** Hiệu ứng gấp đôi cần số người bằng một phần tư.
5. **Chạy lâu hơn.** Lưu ý người quay lại không phải người mới, nên số người tăng chậm hơn số ngày.
6. **Không chạy A/B test.** Phỏng vấn người dùng, thử nghiệm khả dụng, hoặc triển khai kèm theo dõi khi rủi ro thấp.

Cách số 6 là lựa chọn nghiêm túc. Một thí nghiệm không thể trả lời câu hỏi thì tốn thời gian và tạo cảm giác chắc chắn sai lầm.

## 4. Thời gian chạy

- Chạy **trọn tuần**, vì hành vi ngày thường và cuối tuần khác nhau.
- Tính số người từ dữ liệu thật của những người đủ điều kiện, không lấy tổng người dùng hoạt động.
- Ghi ngày kết thúc trước khi bật.

## 5. Tại Big Tech

**Bing.** Trong một thí nghiệm, nhóm Bing cố ý làm chậm phản hồi 250 mili giây. Sau hai tuần trên một phần nhỏ người dùng, tác động lên tỉ lệ nhấp chỉ ở sát ngưỡng có ý nghĩa. Một thí nghiệm lớn hơn nhiều sau đó xác nhận hiệu ứng là thật, với p-value cỡ $2\times10^{-13}$. Cùng một hiệu ứng, khác nhau ở cỡ mẫu.

**Điều kiện để làm theo.** Lưu lượng rất lớn, và metric ảnh hưởng doanh thu đủ nhiều để mức thay đổi nhỏ cũng đáng đo.

**Với công ty nhỏ.** Bảng MDE theo số tuần nên là bước đầu của mọi đề xuất thí nghiệm. Nhiều ý tưởng sẽ dừng ở đây, và đó là kết quả tốt.

## 6. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Lấy hiệu ứng vừa quan sát để tính lại lực kiểm định."** Con số này chỉ là p-value viết theo cách khác, không cho thêm thông tin. Lực phải tính từ hiệu ứng **đáng quan tâm**, định trước.
    - **"Chưa có ý nghĩa thì chạy thêm tới khi có."** Đây là luật dừng phụ thuộc dữ liệu (bài [D1](../d-quy-mo-lon/01-xem-giua-chung.md)).
    - **"MDE là hiệu ứng nhỏ nhất có thể có ý nghĩa."** Ước lượng chỉ cần vượt khoảng $1.96\,\mathrm{SE}$ là có ý nghĩa. MDE $2.8\,\mathrm{SE}$ là mức mà ta phát hiện được 80% số lần.

## 7. Bài tập

1. **(Cơ bản)** Đơn hàng trung bình 200 nghìn, độ lệch chuẩn 300 nghìn. Cần bao nhiêu người mua mỗi nhóm để phát hiện mức tăng 5%?
2. **(Trung bình)** Viết công thức cỡ mẫu khi chia theo tỉ lệ $r:(1-r)$. Chia 10:90 cần tổng số người gấp mấy lần chia đều?
3. **(Trung bình)** Chỉ 20% người dùng thấy thay đổi, hiệu ứng trên họ là $\delta$. So cỡ mẫu khi phân tích mọi người với khi chỉ phân tích nhóm 20%, giả sử phương sai như nhau.
4. **(Quyết định)** Startup có 2000 người dùng mỗi tuần, tỉ lệ mua 3%. Quản lý muốn A/B test bốn phiên bản trang chủ. Bạn tư vấn gì?

Kata đi kèm: `kata_2_sample_size`. Lời giải: [Phần B](../loi-giai/b.md).

Nguồn: [Deng, Xu, Kohavi, Walker (2013)](https://exp-platform.com/cuped/), mục 5.1.
