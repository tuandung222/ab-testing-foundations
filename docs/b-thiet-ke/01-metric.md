# B1. Chọn metric và luật quyết định

!!! abstract "Mục tiêu bài học"
    - Phân biệt metric thành công, metric bảo vệ và metric chẩn đoán.
    - Viết được luật quyết định trước khi chạy, gồm cả điều kiện không triển khai.
    - Chứng minh khi nào phải siết $\alpha$, khi nào phải tăng lực kiểm định.

!!! predict "Dự đoán trước khi đọc"
    Luật triển khai: "doanh thu phải tăng có ý nghĩa **và** 4 metric bảo vệ đều đạt không thua kém".

    1. Có cần chia $\alpha$ cho 5 không?
    2. Mỗi kiểm định có lực 80%. Nếu mọi thứ thật sự tốt, xác suất triển khai được là bao nhiêu?

## 1. Ba loại metric

| Loại | Câu hỏi | Ví dụ |
|---|---|---|
| Thành công | Ý tưởng có đạt mục tiêu không | Tỉ lệ hoàn thành khóa học |
| Bảo vệ (*guardrail*) | Có làm hỏng thứ gì quan trọng không | Độ trễ, tỉ lệ lỗi, tỉ lệ hủy |
| Chẩn đoán | Vì sao kết quả như vậy | Tỉ lệ nhấp vào nút, số bước đã qua |

Metric chẩn đoán giúp hiểu cơ chế, không dùng để tuyên bố thắng.

Một metric thành công tốt cần bốn tính chất: gắn với giá trị lâu dài, thay đổi được trong thời gian thí nghiệm, đủ nhạy, và khó bị làm đẹp. Bốn tính chất này thường kéo về các hướng khác nhau. Doanh thu cả năm gắn với giá trị nhưng quá chậm. Lượt nhấp rất nhạy nhưng dễ tăng bằng tiêu đề gây tò mò.

**Phép thử khó làm đẹp:** liệt kê ba cách làm metric tăng mà người dùng bị thiệt. Mỗi cách tìm được gợi ý một metric bảo vệ.

## 2. Không thua kém

Với metric bảo vệ, câu hỏi hợp lý là "có kém đi quá mức chấp nhận được không". Định trước một biên $m>0$, rồi kiểm định

$$
H_0:\ \tau\le -m\qquad\text{với}\qquad H_1:\ \tau>-m .
$$

Đạt khi cận dưới của khoảng tin cậy 95% nằm trên $-m$. Đây là kiểm định một phía ở mức 2.5%. Công thức này dành cho metric càng cao càng tốt. Với metric càng thấp càng tốt như độ trễ hay tỉ lệ hủy, chiều đảo lại: đạt khi **cận trên** nằm dưới $+m$. Cách này khác hẳn việc thấy "không có ý nghĩa" rồi kết luận an toàn. Một thí nghiệm quá nhỏ gần như luôn "không có ý nghĩa", và sẽ cho qua mọi tác hại.

```python
import numpy as np
from abfound.sim import users
from abfound.stats import diff_in_means

rng = np.random.default_rng(0)
margin, harm = 0.2, -0.4  # metric bảo vệ thật sự giảm 0.4, quá mức cho phép 0.2
for n in (400, 40_000):
    naive = strict = 0
    for _ in range(400):
        d = users(rng, n, effect=harm)
        low, high = diff_in_means(d.y, d.treated).interval()
        naive += low <= 0 <= high  # "không có ý nghĩa nên an toàn"
        strict += low > -margin
    print(n, "luật sai cho qua:", naive / 400, "| không thua kém cho qua:", strict / 400)
```

Với 400 người, luật sai cho qua tác hại này trong hơn 80% số lần.

## 3. Nhiều metric trong một luật

!!! theorem "Mệnh đề B1.1 (tất cả phải đạt)"
    Luật chỉ triển khai khi **mọi** metric bảo vệ đạt không thua kém, mỗi kiểm định ở mức $\alpha$. Nếu ít nhất một metric thật sự vi phạm biên thì xác suất triển khai không quá $\alpha$. Không cần chia $\alpha$.

??? proof "Chứng minh"
    Gọi $j$ là một metric vi phạm. Để triển khai, kiểm định $j$ phải bác bỏ $H_0$ đang đúng của nó, biến cố có xác suất không quá $\alpha$. Đòi hỏi thêm các metric khác chỉ làm xác suất nhỏ đi. $\blacksquare$

!!! theorem "Mệnh đề B1.2 (lực của cả luật)"
    Luật đòi hỏi $M$ kiểm định cùng đạt, mỗi kiểm định có xác suất bỏ lỡ $\beta_j$. Khi mọi metric thật sự tốt, xác suất triển khai ít nhất là $1-\sum_j\beta_j$. Muốn cả luật có lực $1-\beta$, đặt $\beta_j=\beta/M$ là đủ.

??? proof "Chứng minh"
    Không triển khai khi có ít nhất một kiểm định trượt. Theo bất đẳng thức hợp, xác suất này không quá $\sum_j\beta_j$. $\blacksquare$

Trả lời dự đoán: không cần chia $\alpha$ cho các metric bảo vệ. Còn lực thì giảm mạnh: nếu độc lập, $0.8^5\approx33\%$. Phần lớn các ý tưởng tốt sẽ bị chặn nhầm.

Ngược lại, luật "chỉ cần **một trong** $S$ metric thành công thắng" cho $S$ cơ hội báo nhầm, nên phải chia $\alpha/S$.

## 4. Mẫu luật quyết định

Viết trước khi bật thí nghiệm:

> **Triển khai** nếu tỉ lệ hoàn thành tăng có ý nghĩa ở mức 5%, và cận trên của khoảng tin cậy 95% cho mức tăng độ trễ, tỉ lệ lỗi, tỉ lệ hủy đều nằm dưới biên cho phép.
> **Không triển khai** nếu có metric bảo vệ mà cả khoảng tin cậy nằm ngoài biên theo hướng xấu.
> **Trường hợp còn lại:** không triển khai, ghi lại khoảng tin cậy, quyết định có chạy bản lớn hơn hay không.

Biên phải do người chịu trách nhiệm metric đó đồng ý, dựa trên chi phí thật.

## 5. Tại Big Tech

**Spotify.** Schultzberg, Ankargren và Frånberg (2024) công bố luật quyết định dùng ở Spotify. Triển khai khi ít nhất một metric thành công tốt hơn có ý nghĩa, mọi metric bảo vệ đạt không thua kém, không metric nào suy giảm có ý nghĩa, và các kiểm tra chất lượng thí nghiệm đều qua. Kết luận của họ khớp với hai mệnh đề trên: mức $\alpha$ của metric bảo vệ không cần chỉnh cho nhiều phép so, còn sai lầm loại II phải chỉnh để giữ lực. Hàm `decision_levels` trong repo này chỉ tính cho phiên bản đơn giản, gồm metric thành công và metric bảo vệ.

**Điều kiện để làm theo.** Phải thống nhất được biên cho từng metric, và có đủ người dùng cho kiểm định không thua kém. Biên càng hẹp thì càng tốn mẫu.

**Với công ty nhỏ.** Dùng một metric thành công và hai hoặc ba metric bảo vệ.

## 6. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Metric bảo vệ thay đổi không có ý nghĩa thống kê nên an toàn."** Phải kiểm định không thua kém với biên định trước.
    - **"Càng nhiều metric bảo vệ càng an toàn."** Mỗi metric thêm vào làm giảm khả năng triển khai ý tưởng tốt. Chỉ giữ những metric mà nếu nó xấu đi thì sẽ thật sự dừng lại.
    - **"Gộp mọi thứ thành một điểm tổng là xong."** Điểm tổng tiện cho quyết định, nhưng trọng số là một lựa chọn kinh doanh cần được viết ra.

## 7. Bài tập

1. **(Cơ bản)** Ứng dụng giao đồ ăn thử hiển thị món gợi ý lớn hơn. Nêu một metric thành công, ba metric bảo vệ, và cách làm đẹp metric thành công.
2. **(Trung bình)** Tính `decision_levels(success=2, guardrail=4)`. Cỡ mẫu cho một metric bảo vệ, kiểm định một phía mức 2.5%, tăng bao nhiêu so với khi dùng $\beta=0.2$?
3. **(Quyết định)** Doanh thu tăng 2% có ý nghĩa. Tỉ lệ hủy tăng 0.1%, khoảng tin cậy từ −0.3% đến +0.5%, biên cho phép 0.3%. Theo luật ở mục 4, bạn làm gì?

Lời giải: [Phần B](../loi-giai/b.md).

Nguồn: [Schultzberg, Ankargren, Frånberg (2024)](https://arxiv.org/abs/2402.11609).
