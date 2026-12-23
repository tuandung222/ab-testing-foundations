# E2. Chợ hai chiều

!!! abstract "Mục tiêu bài học"
    - Giải thích vì sao A/B test có thể báo tăng lớn khi hiệu ứng thật bằng 0.
    - Thiết kế được thí nghiệm switchback và chọn độ dài khung giờ.

!!! predict "Dự đoán trước khi đọc"
    Sàn quảng cáo thử một giao diện giúp nhà bán hàng thu hút khách tốt hơn 20%. Nửa số nhà bán hàng được dùng. Tổng ngân sách của người mua không đổi.

    1. A/B test báo doanh thu mỗi nhà bán hàng tăng bao nhiêu?
    2. Khi triển khai cho tất cả, doanh thu sàn tăng bao nhiêu?

## 1. Tranh nhau cùng một nguồn

Khách xem phòng này thì không đặt phòng kia. Tài xế nhận cuốc này thì không nhận cuốc khác. Khi hai nhóm dùng chung nguồn cung hoặc ngân sách, nhóm B thắng **bằng cách lấy từ nhóm A**.

!!! theorem "Mệnh đề E2.1 (ngân sách dùng chung)"
    Tổng chi tiêu cố định $B$ được chia cho $N$ nhà bán hàng tỉ lệ với sức hút. Nhóm B (một nửa) có sức hút gấp $r>1$ lần nhóm A. Chênh lệch quan sát trên mỗi nhà bán hàng là

    $$
    \frac{2B}{N}\cdot\frac{r-1}{r+1}>0 ,
    $$

    trong khi hiệu ứng toàn cục bằng 0.

??? proof "Chứng minh"
    Tổng sức hút là $\frac N2(1+r)$. Mỗi nhà bán hàng nhóm A nhận $\frac{2B}{N(1+r)}$, nhóm B nhận $r$ lần con số đó. Hiệu là $\frac{2B(r-1)}{N(1+r)}$. Khi tất cả cùng nhận B, sức hút tương đối trở lại bằng nhau và mỗi nơi nhận $B/N$, giống khi tất cả nhận A. $\blacksquare$

Với $r=1.2$, A/B test báo nhóm B cao hơn nhóm A đúng 20%, còn doanh thu sàn không đổi. Thực tế nằm đâu đó ở giữa, vì ngân sách thường co giãn được một phần.

**Dấu hiệu nhận biết:** nhóm A có kết quả kém hơn chính nó trước thí nghiệm, sau khi đã tính tới mùa vụ.

## 2. Switchback

Thay vì chia người, chia **thời gian và khu vực**. Mỗi khung giờ tại mỗi khu vực, toàn bộ thị trường dùng chung một phiên bản. Trong cùng một khung không còn hai nhóm để tranh nhau.

```text
Khu vực 1 | A | B | B | A | B | A |
Khu vực 2 | B | A | B | B | A | A |
            8h  9h 10h 11h 12h 13h
```

Vấn đề mới là **hiệu ứng còn sót**: tài xế vừa được điều tới khu vực này ở khung trước vẫn còn ở đó.

!!! theorem "Mệnh đề E2.2 (chệch do còn sót)"
    Mỗi khung dài $\ell$ đơn vị thời gian, được chia phiên bản độc lập với xác suất $\frac12$. Trong $b$ đơn vị đầu, kết quả vẫn theo phiên bản của khung trước. Với hiệu ứng thật $\tau$, chênh lệch trung bình có kỳ vọng

    $$
    \tau\Big(1-\frac b\ell\Big).
    $$

    Bỏ $b$ đơn vị đầu của mỗi khung thì hết chệch.

??? proof "Chứng minh"
    Phần $1-b/\ell$ của khung chịu đúng phiên bản được gán, đóng góp $\tau(1-b/\ell)$ vào chênh lệch. Phần còn lại theo phiên bản của khung trước, độc lập với phiên bản khung này, nên có cùng kỳ vọng ở hai nhóm và đóng góp 0. $\blacksquare$

```python
import numpy as np
from abfound.interference import shared_budget, switchback

naive, true = shared_budget(budget=1_000_000, sellers=1000, boost=1.2)
print("A/B theo nhà bán hàng:", round(naive, 1), "| hiệu ứng toàn cục:", true)
rng = np.random.default_rng(0)
for length in (4, 12, 48):
    runs = [switchback(rng, 960 // length, length, carry=2, effect=1.0) for _ in range(2000)]
    print(f"khung {length:2d}: trung bình {np.mean(runs):.2f}, độ lệch chuẩn {np.std(runs):.2f}")
```

Khung dài giảm chệch. Mô phỏng này dùng nhiễu độc lập nên khung dài không làm tăng độ lệch chuẩn. Trên thị trường thật, các thời điểm gần nhau giống nhau, nên ít khung hơn nghĩa là phương sai lớn hơn. Khung ngắn thì ngược lại. Cách chọn: ước lượng thời gian để thị trường trở lại bình thường, rồi đặt khung dài gấp vài lần con số đó. Phân tích với đơn vị là **khung-khu vực**.

## 3. Tại Big Tech

**DoorDash.** Năm 2018, Kastelman và Ramesh giới thiệu cách DoorDash dùng switchback: chia ngẫu nhiên theo khu vực và khung giờ trong ngày, thay vì theo người giao hàng hoặc đơn hàng, để tránh ảnh hưởng mạng lưới. Một [bài viết năm 2025](https://careersatdoordash.com/?p=15257) của đội quảng cáo DoorDash lưu ý rằng switchback thường có lực kiểm định thấp nên cần nhiều dữ liệu.

**LinkedIn.** Với quảng cáo, Liu, Mao và Kang (2020) chia **ngân sách** của mỗi chiến dịch thành hai nửa chạy song song, mỗi nửa một phiên bản. Hai nhóm không còn tranh cùng một ngân sách. Họ báo cáo thiết kế này có lực kiểm định cao hơn tới 30 lần so với các thiết kế thay thế, và cho biết bỏ qua tương tác thường làm hiệu ứng bị ước lượng quá cao.

**Điều kiện để làm theo.** Switchback cần thay đổi bật tắt được theo giờ và tác động ngắn hạn, như giá hay thuật toán điều phối. Chia ngân sách cần hệ thống quảng cáo hỗ trợ.

**Với công ty nhỏ.** Switchback khả thi ngay cả khi chỉ có một thành phố: đổi phiên bản theo khung giờ trong vài tuần. Cân bằng các khung theo giờ và ngày trong tuần.

## 4. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"A/B test thắng 20% thì sàn tăng 20%."** Một phần có thể lấy từ nhóm đối chứng.
    - **"Đổi luân phiên A, B, A, B là đủ."** Luân phiên cố định dễ trùng với nhịp của thị trường. Hãy chia ngẫu nhiên, có cân bằng theo giờ.
    - **"Mỗi khung có 10 000 đơn nên mẫu rất lớn."** Đơn vị là khung-khu vực. Vài trăm khung vẫn là mẫu nhỏ.

## 5. Bài tập

1. **(Cơ bản)** Áp dụng Mệnh đề E2.1 với $B=1$ tỉ, $N=1000$, $r=1.5$.
2. **(Trung bình)** Hiệu ứng còn sót kéo dài 20 phút. Muốn chệch dưới 10%, khung tối thiểu dài bao nhiêu? Nếu bỏ 20 phút đầu, khung 60 phút mất bao nhiêu dữ liệu?
3. **(Trung bình)** Một nửa ngân sách co giãn, một nửa cố định. Mô tả bằng lời kết quả A/B test so với hiệu ứng toàn cục.
4. **(Quyết định)** Ứng dụng gọi xe muốn thử (a) màu bản đồ, (b) thưởng cho tài xế giờ cao điểm, (c) chương trình khách hàng thân thiết. Chọn thiết kế cho từng cái.

Lời giải: [Phần E](../loi-giai/e.md).

Nguồn: [DoorDash (2018)](https://careersatdoordash.com/?p=78), [Liu, Mao, Kang (2020)](https://arxiv.org/abs/2012.08724).
