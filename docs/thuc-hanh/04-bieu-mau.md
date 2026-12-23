# Biểu mẫu

## Kế hoạch thí nghiệm

Điền trước khi bật. Không sửa sau khi đã xem kết quả; nếu buộc phải sửa thì ghi ngày và lý do.

```text
Tên thí nghiệm:                         Người phụ trách:
Giả thuyết: vì [quan sát], thay đổi [X] sẽ làm [metric] tăng, do [cơ chế].

Metric chính:                           Mức tăng tối thiểu đáng làm:
Metric bảo vệ và biên:
Metric chẩn đoán (không dùng để quyết định):

Đơn vị chia nhóm:                       Tỉ lệ chia:
Ai được tính vào phân tích, xác định giống nhau ở hai nhóm thế nào:
Người dùng có ảnh hưởng lẫn nhau không:

Phương sai lấy từ đâu:                  Số người mỗi nhóm:
MDE:                                    Ngày bắt đầu, ngày kết thúc:
Xem giữa chừng: không / có, bằng phương pháp:

Triển khai nếu:
Không triển khai nếu:
Trường hợp còn lại:
```

## Danh sách kiểm tra

**Trước khi bật**

- [ ] Ý tưởng tương tự đã từng được thử chưa, kết quả ra sao?
- [ ] MDE có nhỏ hơn mức tăng hợp lý của ý tưởng không?
- [ ] Hai nhóm ghi log giống nhau chưa?
- [ ] Có cách tắt nhanh nếu gặp sự cố không?

**Khi có kết quả, theo đúng thứ tự**

- [ ] SRM trên toàn bộ, và theo thiết bị, nền tảng, ngày vào
- [ ] Metric trước thí nghiệm có cân bằng giữa hai nhóm không?
- [ ] Đã chạy đủ thời gian trong kế hoạch chưa?
- [ ] Đơn vị phân tích có khớp đơn vị chia nhóm không?
- [ ] Metric bảo vệ có đạt không thua kém không?
- [ ] Metric chính: ước lượng và khoảng tin cậy
- [ ] Nếu kết quả bất thường, đã tìm lỗi đo lường chưa?

**Sau khi quyết định**

- [ ] Lưu kết quả vào kho chung, kể cả khi thua
- [ ] Ghi ước lượng dự kiến để so với số liệu sau triển khai

## Báo cáo một trang

```text
QUYẾT ĐỊNH: triển khai / không triển khai / chạy tiếp, vì [một câu].

Đã thử gì, trên ai, trong bao lâu:

Kết quả chính: [metric] thay đổi [ước lượng], khoảng hợp lý từ [cận dưới] đến [cận trên].
Quy đổi ra giá trị kinh doanh:
Metric bảo vệ: đạt / không đạt, kèm khoảng tin cậy và biên.

Kiểm tra dữ liệu: SRM p = ..., vấn đề phát hiện:
Phân tích nằm ngoài kế hoạch:

Điều chưa chắc chắn:
Bước tiếp theo và người phụ trách:
```
