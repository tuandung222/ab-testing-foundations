# Cách học

## Chọn lộ trình

| Mục tiêu | Thứ tự đọc |
|---|---|
| Chạy được một thí nghiệm đúng trong tuần này | A3, B1, B2, C1, D1, rồi [biểu mẫu](thuc-hanh/04-bieu-mau.md) |
| Nắm vững nền tảng | A tới D theo thứ tự, tự chứng minh các định lý |
| Làm ở sàn giao dịch hoặc mạng xã hội | Lộ trình đầu, thêm C2, E1, E2 |
| Làm sản phẩm AI | Lộ trình đầu, thêm C2, F1, F2 |
| Chuẩn bị phỏng vấn | A tới D, [tám hồ sơ](thuc-hanh/01-ho-so.md), [hai mươi câu](thuc-hanh/03-phong-van.md) |

## Quy trình cho mỗi bài

1. **Dự đoán.** Viết câu trả lời ra giấy, kèm mức tự tin.
2. **Đọc phần tình huống và chạy mô phỏng.** Đổi một tham số trong đoạn code, đoán kết quả trước khi chạy.
3. **Tự chứng minh** định lý trong 10 tới 15 phút trước khi mở phần chứng minh. Lộ trình đầu tiên có thể bỏ qua bước này.
4. **Đọc phần Big Tech** với câu hỏi: công ty của mình có thỏa điều kiện để làm theo không?
5. **Làm bài tập**, ít nhất là bài Quyết định. Viết ra thành câu, như đang gửi cho quản lý.
6. **Làm kata** nếu bài có kata.

Trong bước 2, thay đổi hữu ích nhất thường là đặt hiệu ứng thật bằng 0. Phương pháp tốt phải báo động giả gần đúng mức đã định.

## Chạy code

```bash
uv sync
```

```bash
uv run pytest
```

```bash
uv run pytest katas
```

Lệnh thứ hai kiểm chứng các định lý trong bài giảng. Lệnh thứ ba chấm bài làm, kata chưa làm sẽ được bỏ qua. Định lý D1.1 nằm ở `test_D1_1_*`.

## Bài kiểm tra đầu vào

1. $X$ và $Y$ độc lập, phương sai 4 và 9. Phương sai của $X-Y$ là bao nhiêu?
2. Độ lệch chuẩn và sai số chuẩn khác nhau thế nào?
3. Một xét nghiệm có 5% dương tính giả, bệnh hiếm 1%, phát hiện 90%. Kết quả dương tính thì xác suất có bệnh là bao nhiêu?
4. $Z\sim\mathcal N(0,1)$. $P(|Z|>1.96)$ là bao nhiêu?

??? tip "Đáp án"
    1. 13. 2. Độ lệch chuẩn mô tả dữ liệu, sai số chuẩn mô tả ước lượng. 3. $\frac{0.009}{0.009+0.0495}\approx15\%$. 4. 5%. Sai từ hai câu trở lên thì đọc [Xác suất cần dùng](phu-luc/xac-suat.md) trước.
