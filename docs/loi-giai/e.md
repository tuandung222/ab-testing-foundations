# Lời giải phần E

## E1

**Bài 1.** Chia theo người: 1. Chia theo cụm: $1+0.6\times2=2.2$. Toàn cục: 3.

**Bài 2.** Thiết kế theo người cho $\beta=1$. Sau đó $\gamma=(2.2-1)/0.6=2$. Cách này dựa vào giả định tác động lan truyền **tuyến tính** theo tỉ lệ bạn bè, và chỉ đến từ bạn bè trực tiếp. Tính năng cần đủ đông người dùng mới có ích sẽ vi phạm giả định.

**Bài 3.** $1+499\times0.02=10.98$, nên 50 000 người chỉ tương đương khoảng 4550 người.

**Bài 4.** Chia theo công ty khách hàng hoặc không gian làm việc. Bình luận cần người khác trả lời, và đồng nghiệp thấy hai giao diện khác nhau sẽ rối. Phân tích ở cấp công ty, phân tầng theo quy mô vì công ty lớn chi phối phương sai, và dùng dữ liệu trước thí nghiệm để điều chỉnh.

## E2

**Bài 1.** $\frac{2\times10^9}{1000}\times\frac{0.5}{2.5} = 400\,000$ mỗi nhà bán hàng. Nhóm A nhận 800 nghìn, nhóm B nhận 1.2 triệu, trung bình vẫn là 1 triệu.

**Bài 2.** $20/\ell<0.1$ nên khung phải dài hơn 200 phút. Với khung 60 phút, bỏ 20 phút đầu mất một phần ba dữ liệu nhưng hết chệch theo Mệnh đề E2.2, nếu tác động thật sự hết sau 20 phút.

**Bài 3.** Phần ngân sách co giãn tạo ra tăng trưởng thật, phần cố định chỉ chuyển từ nhóm A sang nhóm B. A/B test cộng cả hai nên lớn hơn hiệu ứng toàn cục, dù hiệu ứng toàn cục vẫn dương.

**Bài 4.** (a) Màu bản đồ: A/B theo người dùng, gần như không có tương tác. (b) Thưởng cho tài xế: switchback theo khu vực và khung giờ, bỏ phần đầu khung, vì tài xế cùng khu vực tranh nhau cuốc xe. (c) Khách hàng thân thiết: chia theo người trong nhiều tháng, có nhóm holdout; switchback không dùng được vì tác động tích lũy lâu dài.

## E3

**Bài 1.** $6(1+\frac12+\frac14+\cdots)=12$, tương đương hai tuần ở mức +6%. Nhân mức +6% với 52 tuần sẽ sai rất xa.

**Bài 2.** Thêm lòng tin (`trust`). Khi đó mọi con đường từ phiên bản tới giữ chân đều đi qua $S$, và trong mô phỏng này không có yếu tố ẩn nào khác. Trong thực tế chỉ đo được một metric gần với lòng tin, ví dụ tỉ lệ thoát ngay sau khi nhấp, nên điều kiện (i) chỉ đúng gần đúng.

**Bài 3.** Ngày 1 chỉ có người dùng nặng, hiệu ứng trung bình là 4. Từ ngày 2 có cả hai nhóm, trung bình là $0.3\times4=1.2$. Đồ thị giảm mạnh dù hiệu ứng lên từng người không hề đổi. Tách theo loại người dùng sẽ thấy hai đường phẳng.

**Bài 4.** Metric chính nên là số ngày hoạt động có ích sau 8 tuần, không phải lượt mở. Metric bảo vệ: tỉ lệ tắt thông báo, tỉ lệ gỡ ứng dụng. Thiết kế: thử nhiều tần suất, chạy ít nhất 6 đến 8 tuần, rồi ngừng gửi ở cả hai nhóm và so tỉ lệ mở, để biết người dùng đã học cách bỏ qua thông báo chưa. Tắt thông báo khó đảo ngược nên cần cân nhắc nặng hơn lượt mở.
