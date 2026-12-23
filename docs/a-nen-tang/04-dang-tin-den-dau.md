# A4. Kết quả có ý nghĩa đáng tin đến đâu

!!! abstract "Mục tiêu bài học"
    - Tính được xác suất một kết quả "thắng" là giả, từ tỉ lệ ý tưởng tốt và lực kiểm định.
    - Giải thích vì sao kết quả gây ngạc nhiên cần bằng chứng mạnh hơn.

!!! predict "Dự đoán trước khi đọc"
    Một nhóm chạy 1000 thí nghiệm. Kinh nghiệm cho thấy khoảng 10% ý tưởng thật sự có tác dụng tốt. Lực kiểm định 80%, $\alpha = 5\%$ hai phía.

    Trong các thí nghiệm cho kết quả dương có ý nghĩa, bao nhiêu phần trăm là giả?

## 1. Đếm trên 1000 thí nghiệm

| | Có tác dụng thật | Không có tác dụng |
|---|---:|---:|
| Số ý tưởng | 100 | 900 |
| Cho kết quả dương có ý nghĩa | 80 (80%) | 22.5 (2.5%) |

Phía "không có tác dụng" chỉ đóng góp 2.5%, vì nửa còn lại của 5% rơi vào phía âm. Tỉ lệ giả là $22.5/(80+22.5) = 22\%$. Con số này cao hơn 5% rất nhiều, dù không ai làm gì sai.

!!! theorem "Mệnh đề A4.1 (rủi ro dương tính giả)"
    Gọi $\pi$ là tỉ lệ ý tưởng có tác dụng, $1-\beta$ là lực kiểm định, $\alpha$ là mức hai phía. Trong các kết quả dương có ý nghĩa, tỉ lệ giả là

    $$
    \mathrm{FPR} = \frac{(1-\pi)\,\alpha/2}{(1-\pi)\,\alpha/2+\pi(1-\beta)} .
    $$

??? proof "Chứng minh"
    Áp dụng định lý Bayes với hai biến cố "không có tác dụng" (xác suất $1-\pi$, cho kết quả dương có ý nghĩa với xác suất $\alpha/2$) và "có tác dụng" (xác suất $\pi$, cho kết quả dương với xác suất $1-\beta$). $\blacksquare$

Công thức coi mọi ý tưởng không tốt đều có hiệu ứng đúng bằng 0. Đây là một đơn giản hóa hữu ích, không phải mô tả chính xác thực tế.

```python
from abfound.stats import false_positive_risk

for rate in (0.33, 0.15, 0.10, 0.08):
    print(f"tỉ lệ thành công {rate:.0%}: {false_positive_risk(rate):.1%} kết quả thắng là giả")
```

## 2. Ba cách làm giảm rủi ro

| Cách | Ví dụ với $\pi=10\%$ | Cái giá |
|---|---|---|
| Hạ $\alpha$ từ 5% xuống 1% | 22% còn khoảng 5% | Cần thêm khoảng một nửa số người |
| Tăng lực từ 80% lên 90% | 22% còn khoảng 20% | Cần thêm khoảng một phần ba |
| Lặp lại thí nghiệm khi thắng | 22% còn dưới 1% | Mất thêm thời gian, chỉ áp dụng cho kết quả thắng |

Lặp lại rất hiệu quả vì chỉ một phần nhỏ thí nghiệm cần lặp. Sau lần thắng đầu, tỉ lệ ý tưởng tốt trong nhóm còn lại đã tăng từ 10% lên 78%.

Lực kiểm định thấp có tác động ngược lại. Với lực 20% và $\pi = 10\%$, hơn một nửa số kết quả thắng là giả. Thí nghiệm nhỏ vì vậy gây hại hai lần: bỏ lỡ ý tưởng tốt, và khi thắng thì khó tin.

## 3. Kết quả quá đẹp

Một thay đổi nhỏ làm doanh thu tăng 20% có nhiều khả năng là lỗi đo lường hơn là đột phá. Lý do nằm trong công thức trên: hiệu ứng lớn như vậy có $\pi$ rất thấp. Quy trình hợp lý khi thấy kết quả bất thường:

1. Kiểm tra tỉ lệ chia nhóm (bài [C1](../c-phan-tich/01-srm.md)).
2. Kiểm tra code ghi log có khác nhau giữa hai phiên bản không.
3. Xem metric có tăng ở một nhóm nhỏ như bot hay một trình duyệt không.
4. Chạy lại với người dùng mới.

Nhớ áp dụng cả khi kết quả xấu bất thường. Chỉ soi kỹ kết quả không vừa ý là một dạng chọn lọc.

## 4. Tại Big Tech

Slide đi kèm paper của Kohavi, Deng và Vermeer (2022) tổng hợp tỉ lệ thí nghiệm thành công từng được công bố và rủi ro tương ứng:

| Nơi báo cáo | Tỉ lệ thành công | Rủi ro dương tính giả |
|---|---:|---:|
| Microsoft | 33% | 5.9% |
| Bing | 15% | 15.0% |
| Booking.com, Google Ads, Netflix | 10% | 22.0% |
| Airbnb Search | 8% | 26.4% |

Cột cuối khớp với Mệnh đề A4.1 ở $\alpha=5\%$ và lực 80%, sai khác 0.1 điểm ở dòng đầu là do làm tròn một phần ba thành 33%. Các tỉ lệ thành công đến từ những thời điểm và định nghĩa khác nhau, nên không dùng để xếp hạng công ty. Điều đáng chú ý là ngay cả những nhóm nhiều kinh nghiệm cũng thất bại phần lớn thời gian. Sản phẩm đã tối ưu lâu năm thì càng khó cải thiện thêm.

**Với công ty nhỏ.** Ghi lại tỉ lệ thắng của chính mình. Nếu nhóm báo thắng 70% số thí nghiệm, hãy kiểm tra quy trình trước khi ăn mừng: có thể nhóm đang xem giữa chừng, chọn metric sau khi thấy kết quả, hoặc không ghi lại thí nghiệm thua.

## 5. Hiểu sai thường gặp

!!! warning "Các phát biểu cần sửa"
    - **"$\alpha=5\%$ nên 95% kết quả thắng là thật."** $\alpha$ tính trên các ý tưởng vô dụng, không tính trên các kết quả thắng.
    - **"Thí nghiệm nhỏ mà vẫn có ý nghĩa thì hiệu ứng phải rất mạnh."** Lực thấp làm rủi ro dương tính giả tăng, và ước lượng bị thổi phồng nhiều hơn (bài [D3](../d-quy-mo-lon/03-nhieu-so-sanh.md)).
    - **"Phần lớn thí nghiệm thất bại nghĩa là nhóm kém."** Tỉ lệ thất bại cao là bình thường. Giá trị của thí nghiệm nằm ở chỗ chặn được các ý tưởng không tốt.

## 6. Bài tập

1. **(Cơ bản)** Tính FPR khi $\pi=20\%$, lực 50%, $\alpha=5\%$.
2. **(Trung bình)** Một kết quả thắng được lặp lại độc lập và lại thắng. Tính FPR sau hai lần với $\pi = 10\%$, lực 80%.
3. **(Trung bình)** Tìm $\alpha$ để FPR bằng 5% khi $\pi=10\%$ và lực 80%.
4. **(Quyết định)** Đổi màu nút làm tăng doanh thu 12%, p = 0.03, 3000 người. Bạn làm gì tiếp theo?

Lời giải: [Phần A](../loi-giai/a.md).

Nguồn: [trang paper](https://exp-platform.com/abtestingintuitionbusters/), [slide của tác giả](https://docs.google.com/presentation/d/18U3rlRmNMUaRvM4JlsuXidpiI8AylWBf/htmlpresent).
