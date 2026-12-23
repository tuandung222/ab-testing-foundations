# Lời giải phần B

## B1

**Bài 1.** Metric thành công: số đơn hoàn tất mỗi người mỗi tuần. Bảo vệ: tỉ lệ hủy đơn, thời gian tải trang, doanh thu của nhà hàng không được gợi ý. Cách làm đẹp: gợi ý món rất rẻ hoặc có khuyến mãi lớn, số đơn tăng nhưng lợi nhuận giảm. Vì vậy cần thêm biên lợi nhuận mỗi đơn.

**Bài 2.** Kết quả là $(0.025,\ 0.04)$: mỗi metric thành công dùng $\alpha=2.5\%$, mỗi kiểm định dùng $\beta=4\%$. Kiểm định không thua kém một phía ở mức 2.5% dùng ngưỡng 1.96. Tỉ lệ cỡ mẫu là $\big(\frac{1.96+1.751}{1.96+0.842}\big)^2 = 1.75$, tức tăng khoảng 75%.

**Bài 3.** Cận trên +0.5% vượt biên 0.3%, nên **chưa đạt** không thua kém. Cũng chưa chứng minh được tác hại, vì khoảng tin cậy chứa cả giá trị dưới biên. Đây là "trường hợp còn lại": không triển khai ngay, chạy bản lớn hơn để thu hẹp khoảng của tỉ lệ hủy. Nên đổi doanh thu tăng 2% và tỉ lệ hủy 0.5% ra cùng đơn vị tiền để quyết định có đáng chạy tiếp không.

## B2

**Bài 1.** $\delta=10$ nghìn, $n = 2\times(2.8\times300/10)^2\approx14\,130$ người **mua** mỗi nhóm. Nếu chỉ 5% người dùng mua hàng thì cần khoảng 283 000 người dùng mỗi nhóm.

**Bài 2.** Tổng số người $N = \frac{\sigma^2(z_{1-\alpha/2}+z_{1-\beta})^2}{r(1-r)\,\delta^2}$. Chia 10:90 cần $\frac{0.25}{0.09}=2.78$ lần.

**Bài 3.** Phân tích mọi người thì hiệu ứng trung bình chỉ còn $0.2\delta$, cần $25$ lần số người trong phân tích. Phân tích nhóm 20% cần $n$ người thuộc nhóm đó, tương ứng $5n$ người vào thí nghiệm. Vậy phân tích đúng nhóm tiết kiệm được 5 lần tổng số người.

**Bài 4.** Giả sử lạc quan rằng mỗi tuần có 2000 người **mới**. Bốn phiên bản thì mỗi tuần mỗi nhóm có 500 người. Sau 4 tuần MDE tương đối khoảng 50%, chưa kể việc so nhiều phiên bản. Thí nghiệm này không trả lời được câu hỏi. Đề xuất: phỏng vấn và thử khả dụng để chọn một phiên bản khác biệt rõ nhất, rồi so nó với bản hiện tại trên metric gần hơn như tỉ lệ bắt đầu mua. Ngay cả hai nhóm sau 4 tuần cũng chỉ phát hiện được mức tăng khoảng 36% ở tỉ lệ mua. Nếu phần lớn là người quay lại thì số người thật còn ít hơn và MDE còn lớn hơn.

## B3

**Bài 1.** (a) Tài khoản, vì gợi ý ảnh hưởng thói quen xem và giữ chân. (b) Có thể chia theo lượt xem nếu chỉ đo tốc độ và người dùng không nhận ra; muốn đo hành vi thì vẫn chia theo người. (c) Theo nhóm người hay liên lạc với nhau, vì tính năng cần cả hai phía.

**Bài 2.** Nhóm B: $\frac{1000\times2\%+50\,000\times1\%}{51\,000}=1.02\%$. Nhóm A: $\frac{99\,000\times2\%+50\,000\times1\%}{149\,000}=1.66\%$. Hai phiên bản giống hệt nhau mà A trông tốt hơn 60%, vì A có tỉ trọng ngày thứ Sáu cao hơn nhiều. Đây là nghịch lý Simpson. Cách sửa: tính hiệu trong từng ngày rồi lấy trung bình có trọng số.

**Bài 3.** Dùng kiểm định $\chi^2$ độc lập trên bảng 2×2, ví dụ `scipy.stats.chi2_contingency`. p-value rất nhỏ là dấu hiệu hai lớp dùng chung cách chia.

**Bài 4.** Hai thay đổi có cùng sửa một phần tử hoặc một tham số không? Có tổ hợp nào tạo trải nghiệm hỏng không, ví dụ giá mới bị che khuất trong giao diện mới? Có lý do để hiệu ứng của giá phụ thuộc giao diện không? Nếu hai câu đầu trả lời "không" thì cho chạy chồng, ở hai lớp độc lập, và xem bảng 2×2 để kiểm tra tương tác lớn. Nếu "có" thì đặt cùng lớp để tách người dùng.
