# Dự án tổng hợp

## Bối cảnh

Một ứng dụng học ngoại ngữ thử màn hình chính mới (phiên bản B), chia 50:50 theo tài khoản trong 14 ngày. Đây là dữ liệu mô phỏng.

Kế hoạch viết trước:

- **Metric chính:** số phút học mỗi người trong thời gian thí nghiệm, $\alpha=5\%$ hai phía.
- **Metric bảo vệ:** thời gian tải trung bình, không được tăng quá 30 ms.
- **Luật quyết định:** triển khai nếu số phút học tăng có ý nghĩa và thời gian tải đạt không thua kém.

Sinh dữ liệu (đừng mở file script, trong đó có đáp án):

```bash
uv run python scripts/du_an.py
```

File `du-an.csv` có các cột:

| Cột | Ý nghĩa |
|---|---|
| `nguoi_dung` | Mã người dùng |
| `nhom` | A hoặc B |
| `thiet_bi` | `ios`, `android`, `android-cu` |
| `ngay_vao` | Ngày đầu tiên vào thí nghiệm, 1 đến 14 |
| `phut_hoc_truoc` | Số phút học trong 14 ngày trước thí nghiệm |
| `phut_hoc` | Số phút học trong thí nghiệm |
| `thoi_gian_tai_ms` | Thời gian tải trung bình |

## Việc cần làm

1. **Trước khi mở dữ liệu:** với 40 000 người mỗi nhóm, độ lệch chuẩn khoảng 20 phút và trung bình khoảng 46 phút, tính MDE theo phần trăm.
2. **Kiểm tra dữ liệu** trước khi xem metric. Liệt kê các kiểm tra đã làm và kết quả của từng cái.
3. **Phân tích** metric chính, có và không có điều chỉnh theo dữ liệu trước thí nghiệm. Phân tích metric bảo vệ.
4. **Viết báo cáo một trang** theo [biểu mẫu](04-bieu-mau.md), kết thúc bằng một quyết định rõ ràng.

## Tiêu chí tự chấm

| Tiêu chí | Đạt khi |
|---|---|
| Kiểm tra dữ liệu | Không dừng ở một phép kiểm tra tổng thể |
| Phân tích | Có ước lượng, khoảng tin cậy, và so được lợi ích của điều chỉnh |
| Metric bảo vệ | Dùng kiểm định không thua kém, không dùng "không có ý nghĩa" |
| Trung thực | Ghi rõ phân tích nào có trong kế hoạch, phân tích nào thêm sau |
| Quyết định | Người không biết thống kê đọc xong biết phải làm gì |

Đối chiếu với [lời giải](../loi-giai/ho-so.md#du-an-tong-hop) sau khi viết xong báo cáo.
