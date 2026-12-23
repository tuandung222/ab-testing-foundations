"""Mô phỏng khi người dùng ảnh hưởng lẫn nhau."""

from __future__ import annotations

import numpy as np


def network(
    rng: np.random.Generator, clusters: int, size: int, friends: int = 10, purity: float = 0.8
) -> tuple[np.ndarray, np.ndarray]:
    """Trả về (cụm của mỗi người, bảng bạn bè). Tỉ lệ ``purity`` bạn bè nằm cùng cụm."""
    n = clusters * size
    cluster = np.repeat(np.arange(clusters), size)
    me = np.arange(n)[:, None]
    # Dịch ít nhất một bước để không ai là bạn của chính mình.
    inside = cluster[:, None] * size + (me + rng.integers(1, size, size=(n, friends))) % size
    outside = (me + rng.integers(1, n, size=(n, friends))) % n
    return cluster, np.where(rng.random((n, friends)) < purity, inside, outside)


def network_outcome(
    rng: np.random.Generator, treated: np.ndarray, friends: np.ndarray, direct: float, spill: float
) -> np.ndarray:
    """Kết quả = hiệu ứng trực tiếp + hiệu ứng lan truyền theo tỉ lệ bạn bè được xử lý + nhiễu."""
    exposure = treated[friends].mean(axis=1)
    return direct * treated + spill * exposure + rng.normal(size=len(treated))


def shared_budget(budget: float, sellers: int, boost: float) -> tuple[float, float]:
    """Thị trường luôn tiêu hết ngân sách, người bán nhóm B hút khách mạnh gấp ``boost`` lần.

    Trả về (chênh lệch B - A trên mỗi người bán khi chia đôi, hiệu ứng thật khi triển khai hết).
    """
    per_unit = budget / (sellers / 2 * (1 + boost))
    all_treated = all_control = budget / sellers  # ngân sách vẫn tiêu hết, chỉ chia lại
    return per_unit * (boost - 1), all_treated - all_control


def switchback(
    rng: np.random.Generator, windows: int, length: int, carry: int, effect: float, sd: float = 1.0
) -> float:
    """Ước lượng hiệu ứng khi ``carry`` bước đầu mỗi khung giờ còn theo trạng thái khung trước."""
    arm = rng.permutation(np.arange(windows) % 2 == 1)
    state = np.repeat(arm, length)
    active = state.copy()
    if carry:
        index = np.arange(len(state))
        early = index % length < carry
        active[early] = state[np.maximum(index[early] // length * length - 1, 0)]
    y = (effect * active + rng.normal(0, sd, len(state))).reshape(windows, length).mean(axis=1)
    return float(y[arm].mean() - y[~arm].mean())
