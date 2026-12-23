"""Khung bài làm. Viết từ trí nhớ, không gọi sẵn hàm trong ``abfound``.

Chấm bài: ``uv run pytest katas``. Kata còn ``NotImplementedError`` sẽ được bỏ qua.
"""

from __future__ import annotations


def kata_1_standard_error(y, treated):
    """Sai số chuẩn của (trung bình nhóm B - trung bình nhóm A). ``treated`` là mảng bool."""
    raise NotImplementedError


def kata_2_sample_size(sd, effect, alpha, power):
    """Số người mỗi nhóm (làm tròn lên) cho kiểm định hai phía."""
    raise NotImplementedError


def kata_3_assign(user_id, layer, share):
    """Trả về "A" hoặc "B". Ổn định theo người dùng, độc lập giữa các lớp, B chiếm ``share``."""
    raise NotImplementedError


def kata_4_srm(counts, ratio):
    """p-value của kiểm định tỉ lệ chia nhóm. Hỗ trợ từ hai nhóm trở lên."""
    raise NotImplementedError


def kata_5_peeking_rate(rng, looks, sims):
    """Mô phỏng: xác suất p < 0.05 ở ít nhất một trong ``looks`` lần xem cách đều, khi không có
    hiệu ứng. Trả về một số."""
    raise NotImplementedError


def kata_6_ratio_se(total, count):
    """Sai số chuẩn của tổng(total) / tổng(count), mỗi phần tử là một người dùng."""
    raise NotImplementedError


def kata_7_cuped(y, pre):
    """Metric sau khi điều chỉnh theo dữ liệu trước thí nghiệm, giữ nguyên trung bình chung."""
    raise NotImplementedError


def kata_8_always_valid(diff, variance, tau):
    """p-value luôn hợp lệ theo thời gian cho một chuỗi hiệu ước lượng và phương sai của nó."""
    raise NotImplementedError
