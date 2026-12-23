# A/B Testing Foundations

Bài giảng tiếng Việt về A/B testing cho Data Scientist, gồm ba lớp trong mỗi bài: hiểu vấn đề qua mô phỏng, suy ra công thức thống kê, và xem các công ty lớn xử lý ra sao dựa trên tài liệu họ đã công bố.

- **18 bài, 6 phần:** nền tảng, thiết kế, phân tích, suy luận ở quy mô lớn, khi giả định vỡ, hệ thống hiện đại.
- **Bộ mô phỏng biết trước đáp án thật**, để thấy một phương pháp sai ở đâu và sai bao nhiêu.
- **Mỗi định lý có chứng minh và ít nhất một test cùng số hiệu.** Định lý D1.1 nằm ở `test_D1_1_*`.
- **8 kata, 8 hồ sơ thí nghiệm cần thẩm định, 1 dự án tổng hợp, 20 câu phỏng vấn.** Tất cả có lời giải hoặc tiêu chí chấm.

## Bắt đầu

Cần Python 3.11 đến 3.13 và [`uv`](https://docs.astral.sh/uv/).

```bash
uv sync
```

Xem bài giảng tại http://127.0.0.1:8000/ab-testing-foundations/:

```bash
uv run mkdocs serve
```

Kiểm chứng mọi định lý:

```bash
uv run pytest
```

Chấm bài làm trong `katas/bai_lam.py` (kata chưa làm được bỏ qua):

```bash
uv run pytest katas
```

## Cấu trúc

```text
docs/               bài giảng (MkDocs), hồ sơ, lời giải, phụ lục
src/abfound/        bộ mô phỏng và hàm thống kê, chỉ dùng numpy và scipy
tests/              test cho từng định lý, và test đối chiếu bài giảng với code
katas/bai_lam.py    khung bài làm
katas/solutions/    lời giải tham khảo
scripts/ve_hinh.py  vẽ lại các hình
scripts/du_an.py    sinh dữ liệu cho dự án tổng hợp
```

## Giấy phép

[CC BY 4.0](LICENSE). Các tài liệu được trích dẫn thuộc về tác giả của chúng, danh sách ở [docs/phu-luc/tai-lieu.md](docs/phu-luc/tai-lieu.md).
