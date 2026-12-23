# D1. Xem kết quả giữa chừng

!!! abstract "Mục tiêu bài học"
    - Tính được tỉ lệ báo động giả khi xem kết quả nhiều lần, thay vì chỉ nhớ rằng "không nên xem".
    - Chứng minh rằng nếu xem mãi thì gần như chắc chắn sẽ thấy "có ý nghĩa", kể cả khi hai phiên bản giống hệt nhau.
    - Phân biệt được việc xem để theo dõi sự cố với việc xem để quyết định dừng.

!!! predict "Dự đoán trước khi đọc"
    Một thí nghiệm A/A (hai nhóm nhận cùng một phiên bản) chạy 14 ngày. Mỗi sáng nhóm mở bảng kết quả, thấy p < 0.05 thì dừng và công bố.

    1. Xác suất công bố nhầm là bao nhiêu: 5%, 10%, 20% hay cao hơn?
    2. Nếu chạy thí nghiệm lâu gấp đôi và vẫn xem mỗi ngày, xác suất này tăng, giảm hay giữ nguyên?

## 1. Tình huống

Nhóm sản phẩm thử một nút đăng ký mới (ví dụ giả định, số liệu chỉ để minh họa). Kế hoạch là 14 ngày. Ngày thứ 5, bảng kết quả hiện p = 0.03. Trưởng nhóm muốn dừng ngay để kịp ra mắt.

Con số 5% trong kiểm định thông thường là lời hứa cho **một lần nhìn, tại thời điểm đã định trước**. Nhóm này lại dùng luật khác: dừng ở bất kỳ ngày nào có p < 0.05. Luật khác thì tỉ lệ sai cũng khác.

```python
import numpy as np
from abfound.sequential import running_difference

rng = np.random.default_rng(0)
diff, var = running_difference(rng, sims=20_000, looks=14, per_look=1000)  # A/A, 14 ngày
z = diff / np.sqrt(var)
print("chỉ xem ngày 14 :", (np.abs(z[:, -1]) > 1.96).mean())
print("xem mỗi ngày    :", (np.abs(z) > 1.96).any(axis=1).mean())
```

Kết quả khoảng 5% và 22%. Cứ khoảng năm thí nghiệm A/A thì có một thí nghiệm bị công bố là thắng hoặc thua.

## 2. Vì sao xem nhiều lần làm tăng sai lầm

Mỗi lần xem là thêm một cơ hội để nhiễu vượt ngưỡng, và luật "dừng khi thấy ý nghĩa" giữ lại đúng những lần vượt. Các lần xem có tương quan, vì kết quả ngày 6 chứa toàn bộ dữ liệu của 5 ngày trước. Do đó tỉ lệ sai tăng chậm hơn trường hợp độc lập, nhưng vẫn tăng.

| Số lần xem, cách đều | Báo động giả thật | Nếu các lần xem độc lập |
|---:|---:|---:|
| 1 | 5.0% | 5.0% |
| 2 | 8.3% | 9.8% |
| 5 | 14.2% | 22.6% |
| 10 | 19.3% | 40.1% |
| 14 | 22.0% | 51.2% |
| 50 | 32.0% | 92.3% |

Cột giữa được tính bằng tích phân số trong hàm `crossing_probability`, không phải mô phỏng.

![Tỉ lệ báo động giả tăng theo số lần xem kết quả](../assets/d1-xem-nhieu-lan.svg)

## 3. Xem mãi thì chắc chắn sai

Bảng trên dừng ở 50 lần. Nếu không có điểm dừng thì sao?

!!! theorem "Định lý D1.1 (xem không giới hạn)"
    Dữ liệu chuẩn, không có hiệu ứng, ngưỡng $c$ bất kỳ. Nếu xem kết quả ở các cỡ mẫu $n, 2n, 4n, 8n,\dots$ thì xác suất chưa lần nào vượt ngưỡng sau $K$ lần xem không quá $(1-\rho)^{K-1}$, với

    $$
    \rho = P\big(|W|>c\sqrt2\big) > 0,\qquad W\sim\mathcal N(0,1).
    $$

    Khi $K\to\infty$, xác suất báo động giả tiến tới 1.

??? tip "Gợi ý"
    Sau khi cỡ mẫu tăng gấp đôi, nửa dữ liệu mới độc lập với nửa cũ. Viết $Z_{k}$ theo $Z_{k-1}$ và phần mới.

??? proof "Chứng minh"
    Gọi $Z_k$ là thống kê z ở lần xem thứ $k$. Một nửa dữ liệu lúc đó là dữ liệu cũ, nửa còn lại là mới, nên

    $$
    Z_k = \tfrac1{\sqrt2}Z_{k-1}+\tfrac1{\sqrt2}W_k,\qquad W_k\sim\mathcal N(0,1)\text{ độc lập với quá khứ}.
    $$

    Với mọi giá trị $a = Z_{k-1}/\sqrt2$, ta có

    $$
    P(|a+W_k/\sqrt2|>c)\ge P(|W_k|/\sqrt2>c) = \rho.
    $$

    Lý do: mật độ chuẩn đối xứng và giảm dần từ tâm, nên đoạn $[-c,c]$ chứa nhiều xác suất nhất khi tâm nằm ở 0.

    Vậy ở mỗi lần xem từ lần thứ hai, dù quá khứ thế nào, xác suất vượt ngưỡng ít nhất là $\rho$. Xác suất không vượt trong $K-1$ lần liên tiếp không quá $(1-\rho)^{K-1}\to0$. $\blacksquare$

Với $c = 1.96$, $\rho\approx0.0056$, nên việc tiến tới 1 diễn ra chậm. Điểm quan trọng là **không có ngưỡng cố định nào an toàn** nếu cho phép xem vô hạn lần: tăng ngưỡng lên 3 hay 4 chỉ làm chậm lại. Bài [D2](02-kiem-dinh-tuan-tu.md) giải quyết bằng ngưỡng rộng dần theo thời gian.

Câu dự đoán thứ hai: chạy lâu gấp đôi và vẫn xem mỗi ngày thì báo động giả **tăng**, vì có thêm lần xem. Thêm dữ liệu không sửa được luật dừng sai.

## 4. Dừng sớm còn làm phóng đại hiệu quả

Kể cả khi hiệu ứng có thật, luật dừng này chọn đúng lúc nhiễu đang đẩy kết quả lên cao.

```python
import numpy as np
from abfound.sequential import running_difference

rng = np.random.default_rng(1)
true = 0.05
diff, var = running_difference(rng, sims=20_000, looks=14, per_look=500, effect=true)
hit = diff / np.sqrt(var) > 1.96
stopped = hit.any(axis=1)
first = hit.argmax(axis=1)
estimate = diff[np.arange(len(diff)), first][stopped]
print("hiệu ứng thật:", true, "| trung bình khi dừng sớm:", estimate.mean().round(3))
```

Trong mô phỏng này, ước lượng lúc dừng cao gấp khoảng 1.6 lần hiệu ứng thật. Bài [D3](03-nhieu-so-sanh.md) phân tích hiện tượng này dưới tên "người thắng bị thổi phồng".

## 5. Tại Big Tech

**Optimizely.** Johari, Pekelis và Walsh mô tả vấn đề này trên một nền tảng A/B testing thương mại lớn, được chú thích trong paper là Optimizely. Họ nêu rằng ở cỡ mẫu 10 000, sai lầm loại I có thể dễ dàng tăng gấp năm lần nếu người dùng theo dõi liên tục. Thay vì cấm người dùng xem, họ đổi cách tính p-value để con số hiển thị vẫn đúng khi bị xem liên tục.

**Điều kiện để làm theo.** Cần một nền tảng tự động tính và hiển thị kết quả. Nếu nhóm phân tích thủ công một lần vào ngày cuối, cam kết trước ngày phân tích là đủ.

**Với công ty nhỏ.** Hai mức đơn giản, không cần xây nền tảng:

1. Ghi ngày kết thúc và cỡ mẫu vào tài liệu trước khi bật thí nghiệm. Chỉ đọc p-value của metric chính vào ngày đó.
2. Nếu buộc phải xem vài lần, định trước số lần xem và dùng ngưỡng chặt hơn. Với 5 lần cách đều, ngưỡng chung là $|z|>2.41$, tức p < 0.016.

## 6. Những gì vẫn nên xem mỗi ngày

Cấm xem mọi thứ sẽ nguy hiểm. Các mục sau nên được theo dõi liên tục, vì mục đích là phát hiện hỏng hóc chứ không phải tuyên bố thắng:

| Nên xem hằng ngày | Lý do | Lưu ý |
|---|---|---|
| Tỉ lệ chia nhóm | Phát hiện lỗi hệ thống (bài [C1](../c-phan-tich/01-srm.md)) | Dùng ngưỡng rất chặt |
| Lỗi, độ trễ, sập ứng dụng | Cần dừng ngay nếu gây hại | Dùng ngưỡng cảnh báo riêng |
| Dữ liệu có đổ về đủ không | Tránh mất cả thí nghiệm | Không liên quan tới hiệu ứng |

Dừng sớm vì gây hại là quyết định hợp lý. Khi đó nên ghi rõ là dừng vì an toàn, và không báo cáo con số lúc dừng như một ước lượng chính xác.

## 7. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Có ý nghĩa ở ngày 5 thì ngày 14 cũng sẽ có."** Kết quả có thể vượt ngưỡng rồi quay lại. Đó chính là lý do tỉ lệ sai tăng khi được phép dừng ở lần vượt đầu tiên.
    - **"Xem mà không dừng thì không sao."** Đúng nếu quyết định thật sự không phụ thuộc vào điều đã thấy. Kéo dài thí nghiệm vì "gần có ý nghĩa" cũng là một luật dừng phụ thuộc dữ liệu.
    - **"Mẫu lớn thì xem thoải mái."** Bảng ở mục 2 không phụ thuộc cỡ mẫu, chỉ phụ thuộc số lần xem và khoảng cách giữa chúng.

## 8. Bài tập

1. **(Cơ bản)** Dùng `crossing_probability` tính báo động giả khi xem 3 lần với ngưỡng 1.96. So với cận $3\times5\%$.
2. **(Trung bình)** Nhóm chỉ kéo dài thí nghiệm thêm một lần, và chỉ khi $0.05<p<0.10$ ở ngày cuối dự kiến, với lượng dữ liệu thêm bằng dữ liệu cũ. Mô phỏng tỉ lệ báo động giả của luật này.
3. **(Trung bình)** Trong Định lý D1.1, thay việc nhân đôi cỡ mẫu bằng nhân $M$ lần. Viết lại $\rho$ theo $M$. Vì sao $M$ lớn làm cận chặt hơn trên mỗi lần xem?
4. **(Quyết định)** Trưởng nhóm muốn dừng ở ngày 5 vì p = 0.03. Viết một tin nhắn dưới 100 từ, đề xuất bước tiếp theo mà không dùng thuật ngữ thống kê.

Kata đi kèm: `kata_5_peeking_rate`. Lời giải: [Phần D](../loi-giai/d.md).

Nguồn: [Johari, Pekelis, Walsh (2015)](https://arxiv.org/abs/1512.04922).
