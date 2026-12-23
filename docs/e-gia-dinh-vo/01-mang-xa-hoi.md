# E1. Người dùng ảnh hưởng lẫn nhau

!!! abstract "Mục tiêu bài học"
    - Nhận ra khi nào kết quả của một người phụ thuộc phiên bản của người khác.
    - Tính được A/B test thông thường bỏ sót phần nào của hiệu ứng.
    - Hiểu đánh đổi giữa chệch và phương sai khi chia theo cụm.

!!! predict "Dự đoán trước khi đọc"
    Ứng dụng nhắn tin thử tính năng gửi nhãn dán. Nửa số người dùng, chọn ngẫu nhiên, có tính năng này. Người nhận nhãn dán, dù thuộc nhóm nào, cũng trả lời nhiều hơn.

    A/B test sẽ cho hiệu ứng lớn hơn hay nhỏ hơn hiệu ứng khi mọi người đều có tính năng?

## 1. Giả định bị vỡ

Phần A giả định kết quả của mỗi người chỉ phụ thuộc phiên bản của chính họ. Trong ví dụ trên, nhóm A cũng hưởng lợi từ nhãn dán do nhóm B gửi. Nhóm đối chứng không còn đại diện cho thế giới không có tính năng.

Câu hỏi kinh doanh là **hiệu ứng toàn cục**: so thế giới mọi người đều có tính năng với thế giới không ai có.

Mô hình đơn giản: người $i$ có $W_i=1$ nếu thuộc nhóm B, $F_i$ là tỉ lệ bạn bè thuộc nhóm B, và

$$
Y_i = a+\beta W_i+\gamma F_i+\varepsilon_i .
$$

$\beta$ là tác động trực tiếp, $\gamma$ là tác động lan truyền. Hiệu ứng toàn cục là $\beta+\gamma$.

!!! theorem "Định lý E1.1 (chia theo cụm bắt được bao nhiêu)"
    Mỗi cụm được chia độc lập với xác suất $\frac12$, cả cụm cùng một phiên bản. Trung bình một tỉ lệ $\kappa$ bạn bè của một người nằm cùng cụm với họ. Khi số cụm lớn, chênh lệch giữa hai nhóm có kỳ vọng xấp xỉ

    $$
    \beta+\kappa\,\gamma .
    $$

    Chia theo từng người ứng với $\kappa=0$.

??? tip "Gợi ý"
    Bạn cùng cụm luôn cùng phiên bản với mình. Bạn khác cụm có phiên bản độc lập.

??? proof "Chứng minh"
    Với người $i$ có tỉ lệ $\kappa_i$ bạn cùng cụm: $E[F_i\mid W_i=1] = \kappa_i+\frac12(1-\kappa_i)$ và $E[F_i\mid W_i=0] = \frac12(1-\kappa_i)$. Hiệu là $\kappa_i$. Lấy trung bình trên mọi người rồi nhân $\gamma$, cộng tác động trực tiếp $\beta$. $\blacksquare$

Trả lời dự đoán: A/B test theo người chỉ thấy $\beta$, bỏ sót toàn bộ $\gamma$. Với tác động lan truyền dương, kết quả **thấp hơn** hiệu ứng toàn cục.

```python
import numpy as np
from abfound.interference import network, network_outcome

rng = np.random.default_rng(0)
cluster, friends = network(rng, clusters=400, size=50, purity=0.8)
by_user, by_cluster = [], []
for _ in range(300):
    for out, w in (
        (by_user, rng.random(len(cluster)) < 0.5),
        (by_cluster, (rng.random(400) < 0.5)[cluster]),
    ):
        y = network_outcome(rng, w, friends, direct=0.1, spill=0.2)
        y += 0.3 * rng.normal(size=400)[cluster]  # người cùng cụm giống nhau
        out.append(y[w].mean() - y[~w].mean())
print("hiệu ứng toàn cục: 0.30")
print("chia theo người  :", np.mean(by_user).round(3), "±", np.std(by_user).round(3))
print("chia theo cụm    :", np.mean(by_cluster).round(3), "±", np.std(by_cluster).round(3))
```

Chia theo cụm gần sự thật hơn, đổi lại độ lệch chuẩn cao hơn khoảng hai lần.

## 2. Đánh đổi

Cụm lớn giữ được nhiều bạn bè bên trong ($\kappa$ cao, ít chệch), nhưng số cụm ít đi. Khi người trong cùng cụm giống nhau, phương sai tăng theo hiệu ứng thiết kế ở Mệnh đề C2.1. Phân tích phải coi **cụm** là đơn vị.

| Thiết kế | Chệch | Phương sai | Hợp khi |
|---|---|---|---|
| Theo người | Bỏ sót lan truyền | Thấp nhất | Lan truyền yếu |
| Theo cụm bạn bè | Còn $(1-\kappa)\gamma$ | Cao hơn | Đồ thị chia cụm được |
| Theo thành phố, vùng | Thấp | Rất cao | Tương tác mang tính địa lý |

Một mẹo chẩn đoán: chạy **đồng thời** một phần lưu lượng chia theo người và một phần chia theo cụm. Nếu hai ước lượng khác nhau rõ rệt, có lan truyền.

## 3. Tại Big Tech

**LinkedIn.** Saint-Jacques và cộng sự (2019) dùng *ego-cluster*: mỗi cụm gồm một người trung tâm và các kết nối của người đó. Họ cho mọi người trung tâm cùng một phiên bản và chỉ thay đổi phiên bản của những người xung quanh, nhờ vậy đo riêng tác động lan truyền. Thiết kế tạo khoảng 200 000 người trung tâm và cần khoảng 10 triệu thành viên. Một cách chia nhóm giảm phương sai đưa hiệu ứng nhỏ nhất phát hiện được từ 1.5% xuống 1%.

**Facebook.** Karrer và cộng sự (2020) chạy thí nghiệm hỗn hợp, phần chia theo người và phần chia theo cụm song song. Họ kết luận rằng cụm không đều nhau có thể xử lý lan truyền tốt hơn cụm đều mà không mất độ chính xác, và điều chỉnh hồi quy theo cụm giúp tăng độ chính xác.

**Điều kiện để làm theo.** Có dữ liệu đồ thị quan hệ, và quy mô đủ lớn để còn nhiều cụm.

**Với công ty nhỏ.** Dùng ranh giới có sẵn: lớp học, công ty khách hàng, thành phố. Nếu chỉ có vài cụm, thí nghiệm gần như chắc chắn thiếu lực. Khi đó nên báo cáo kết quả theo người, kèm chiều chệch dự kiến.

## 4. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Lan truyền luôn làm kết quả thấp hơn thật."** Lan truyền dương làm thấp hơn. Khi hai nhóm tranh nhau tài nguyên, kết quả bị **thổi phồng** (bài [E2](02-cho-hai-chieu.md)).
    - **"Chia theo cụm rồi phân tích theo người như thường."** Sai số chuẩn sẽ quá nhỏ.
    - **"Ngẫu nhiên hóa đúng nên không chệch."** Định lý A1.2 cần giả định mỗi người chỉ phụ thuộc phiên bản của mình.

## 5. Bài tập

1. **(Cơ bản)** $\beta=1$, $\gamma=2$, $\kappa=0.6$. Tính ước lượng của hai thiết kế và hiệu ứng toàn cục.
2. **(Trung bình)** Dùng cả hai ước lượng ở bài 1 và $\kappa$ đã biết để suy ra $\beta$ và $\gamma$. Cách này dựa vào giả định nào?
3. **(Trung bình)** 100 cụm, mỗi cụm 500 người, tương quan trong cụm 0.02. Số người hiệu dụng là bao nhiêu?
4. **(Quyết định)** Ứng dụng ghi chú cho doanh nghiệp thử tính năng bình luận chung. Chọn đơn vị chia nhóm và giải thích.

Lời giải: [Phần E](../loi-giai/e.md).

Nguồn: [Saint-Jacques và cộng sự (2019)](https://arxiv.org/abs/1903.08755), [Karrer và cộng sự (2020)](https://arxiv.org/abs/2012.08591).
