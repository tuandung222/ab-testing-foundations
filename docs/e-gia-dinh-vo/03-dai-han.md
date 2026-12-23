# E3. Hiệu ứng dài hạn

!!! abstract "Mục tiêu bài học"
    - Phân biệt hiệu ứng mới lạ, hiệu ứng học dần và thay đổi cơ cấu người dùng.
    - Biết metric thay thế cần điều kiện gì mới đại diện được cho kết quả dài hạn.
    - Hiểu thiết kế đo riêng phần người dùng thay đổi hành vi.

!!! predict "Dự đoán trước khi đọc"
    Tăng số quảng cáo trên trang tìm kiếm làm doanh thu tăng 5% trong thí nghiệm hai tuần.

    Sau một năm, mức tăng này sẽ giữ nguyên, lớn hơn hay nhỏ hơn? Làm sao biết mà không phải đợi một năm?

## 1. Hiệu ứng thay đổi theo thời gian

| Hiện tượng | Biểu hiện | Ví dụ |
|---|---|---|
| Mới lạ | Cao lúc đầu rồi giảm | Biểu tượng mới được nhấp vì tò mò |
| Học dần | Thấp lúc đầu rồi tăng | Giao diện mới cần thời gian làm quen |
| Mệt mỏi | Xấu dần | Thông báo dày làm người dùng tắt hẳn |

**Kiểm tra nhanh:** vẽ hiệu ứng theo **số ngày kể từ khi mỗi người bắt đầu thấy phiên bản**, và so người dùng mới với người dùng cũ. Người dùng mới không có thói quen cũ nên ít bị hiệu ứng mới lạ.

Cẩn thận với đồ thị hiệu ứng theo ngày trên lịch. Người dùng thường xuyên vào thí nghiệm sớm, người dùng thưa vào muộn. Hiệu ứng có thể trông như đang giảm chỉ vì cơ cấu người dùng đổi.

## 2. Tách phần người dùng đã học

Google cần biết: phần nào của thay đổi là do giao diện hiện tại, phần nào do người dùng **đã thay đổi thói quen**?

!!! theorem "Mệnh đề E3.1 (giai đoạn sau)"
    Chia ngẫu nhiên hai nhóm. Trong giai đoạn xử lý, nhóm B nhận phiên bản B, nhóm A nhận A. Sau đó **cả hai nhóm cùng nhận** A. Nếu không có khác biệt trong việc rời bỏ, chênh lệch ở giai đoạn sau ước lượng không chệch tác động của việc *đã từng* trải qua phiên bản B lên hành vi dưới phiên bản A.

??? proof "Chứng minh"
    Định nghĩa kết quả tiềm năng $Y_i(h)$ là metric ở giai đoạn sau, khi đang nhận A và có lịch sử $h\in\{A,B\}$. Lịch sử được gán ngẫu nhiên, nên Định lý A1.2 áp dụng cho $Y_i(B)-Y_i(A)$. Phiên bản hiện tại giống nhau ở hai nhóm nên không góp vào chênh lệch. $\blacksquare$

Hạn chế: chỉ đo được sau khi ngừng xử lý, và người dùng có thể quên dần thói quen mới. Google phát triển thêm một thiết kế khác cho phép theo dõi việc học trong lúc thí nghiệm vẫn chạy: so nhóm dùng B liên tục với một nhóm được chọn lại mỗi ngày để dùng B trong đúng ngày đó. Hai nhóm cùng thấy B hôm nay, chỉ khác ở lịch sử.

## 3. Metric thay thế

Không thể đợi một năm cho mỗi quyết định. Ta muốn một metric ngắn hạn $S$ đại diện cho kết quả dài hạn $Y$.

!!! theorem "Mệnh đề E3.2 (điều kiện thay thế)"
    Giả sử (i) khi đã biết $S$, kết quả dài hạn không còn phụ thuộc phiên bản: $E[Y\mid S,W]=E[Y\mid S]=:g(S)$. Khi đó hiệu ứng dài hạn bằng hiệu ứng ngắn hạn lên $g(S)$:

    $$
    E[Y\mid W=1]-E[Y\mid W=0] = E[g(S)\mid W=1]-E[g(S)\mid W=0] .
    $$

    Nếu (i) sai và $E[Y\mid S,W] = g(S)+\eta W$ thì dự báo từ $S$ bỏ sót đúng $\eta$.

??? proof "Chứng minh"
    Lấy kỳ vọng lặp:

    $$
    E[Y\mid W=w] = E\big[E[Y\mid S,W=w]\mid W=w\big] = E[g(S)\mid W=w]+\eta w,
    $$

    với $\eta=0$ khi (i) đúng. Trừ hai trường hợp. $\blacksquare$

Điều kiện (i) đòi hỏi hai điều. **Mọi con đường** từ phiên bản tới kết quả dài hạn phải đi qua $S$, và không có yếu tố chưa đo nào cùng ảnh hưởng tới $S$ và $Y$. Tương quan cao giữa $S$ và $Y$ không đủ để bảo đảm điều này.

```python
import numpy as np

rng = np.random.default_rng(0)
n = 400_000
w = rng.random(n) < 0.5
clicks = 1.0 * w + rng.normal(size=n)  # tiêu đề gây tò mò làm tăng lượt nhấp
trust = -1.5 * w + rng.normal(size=n)  # và làm giảm lòng tin, không ai đo
retention = 0.8 * clicks + trust + rng.normal(size=n)
print(
    "tương quan nhấp và giữ chân (nhóm A):", np.corrcoef(clicks[~w], retention[~w])[0, 1].round(2)
)
print("dự báo từ lượt nhấp:", (0.8 * (clicks[w].mean() - clicks[~w].mean())).round(2))
print("hiệu ứng thật      :", (retention[w].mean() - retention[~w].mean()).round(2))
```

Lượt nhấp tương quan dương với giữ chân, vậy mà dự báo sai cả dấu.

**Cách kiểm tra metric thay thế:** lấy các thí nghiệm cũ có theo dõi dài hạn, so hiệu ứng lên $S$ với hiệu ứng lên $Y$ qua nhiều thí nghiệm. Metric tốt dự đoán đúng dấu và gần đúng độ lớn.

## 4. Tại Big Tech

**Google.** Hohnhold, O'Brien và Tang (KDD 2015) nghiên cứu việc người dùng học cách chú ý hoặc bỏ qua quảng cáo. Kết luận chính là thói quen này chủ yếu phụ thuộc **chất lượng** của các quảng cáo từng thấy. Họ dùng nhiều nghiên cứu dài để xây mô hình dự báo tác động dài hạn từ các metric ngắn hạn. Kết quả góp phần dẫn tới thay đổi cách xếp hạng quảng cáo, và giảm 50% lượng quảng cáo tìm kiếm trên di động. Họ ước tính doanh thu dài hạn vẫn tăng, dù giảm quảng cáo làm mất doanh thu trước mắt.

**Điều kiện để làm theo.** Nghiên cứu dài khoảng ba tháng, người dùng nhận diện được ổn định theo thời gian, và chấp nhận chi phí.

**Với công ty nhỏ.** Hai việc khả thi: giữ một nhóm holdout nhỏ trong ba tới sáu tháng cho các thay đổi quan trọng, và luôn đặt metric chất lượng như tỉ lệ hủy, khiếu nại cạnh metric doanh thu ngắn hạn.

## 5. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"Chạy lâu hơn là đo được dài hạn."** Cookie bị xóa, người dùng rời đi, và nhóm còn lại không còn đại diện.
    - **"Metric thay thế tương quan 0.9 với doanh thu năm nên dùng được."** Cần điều kiện (i), không chỉ cần tương quan.
    - **"Hiệu ứng giảm theo ngày nên là hiệu ứng mới lạ."** Có thể do cơ cấu người dùng thay đổi. Hãy xem theo số ngày kể từ lần đầu tiếp xúc.

## 6. Bài tập

1. **(Cơ bản)** Hiệu ứng tuần 1 là +6%, tuần 2 là +3%, tuần 3 là +1.5%. Nếu tiếp tục giảm một nửa mỗi tuần, tổng tác động sau nhiều tuần tương đương mấy tuần ở mức +6%?
2. **(Trung bình)** Trong ví dụ mã ở mục 3, thêm metric nào vào $S$ để điều kiện (i) đúng?
3. **(Trung bình)** Người dùng nặng (30%, hiệu ứng +4) vào ngày đầu, người dùng nhẹ (70%, hiệu ứng 0) đều vào ngày 2. Vẽ hiệu ứng trung bình tích lũy theo ngày và giải thích.
4. **(Quyết định)** Thông báo đẩy mỗi ngày tăng mở ứng dụng 8% trong hai tuần. Đề xuất metric và thiết kế trước khi triển khai.

Lời giải: [Phần E](../loi-giai/e.md).

Nguồn: [Hohnhold, O'Brien, Tang (2015)](https://research.google/pubs/pub43887/), [bài viết của tác giả](https://www.unofficialgoogledatascience.com/2015/10/experiment-design-and-modeling-for-long.html).
