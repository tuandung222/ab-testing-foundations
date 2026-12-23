"""Nhìn kết quả nhiều lần và kiểm định tuần tự."""

from __future__ import annotations

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm


def crossing_probability(z_bounds: np.ndarray, drift: float = 0.0, grid: int = 801) -> np.ndarray:
    """Xác suất tích lũy |Z_k| vượt ngưỡng ở lần nhìn 1..K, các lần nhìn cách đều nhau.

    ``drift`` là kỳ vọng của Z ở lần nhìn cuối. Tính bằng tích phân số, không mô phỏng.
    """
    z_bounds = np.asarray(z_bounds, float)
    step_mean = drift / np.sqrt(len(z_bounds))
    points, density, out = np.array([0.0]), np.array([1.0]), []
    for bound in z_bounds * np.sqrt(np.arange(1, len(z_bounds) + 1)):
        new = np.linspace(-bound, bound, grid)
        spread = norm.pdf(new[:, None] - points[None, :] - step_mean)
        value = spread @ density
        weight = np.full(grid, new[1] - new[0])
        weight[[0, -1]] /= 2
        points, density = new, value * weight
        out.append(1 - density.sum())
    return np.array(out)


def constant_bound(looks: int, alpha: float = 0.05) -> float:
    """Ngưỡng z của Pocock: dùng chung một ngưỡng cho mọi lần nhìn."""
    error = lambda c: crossing_probability(np.full(looks, c))[-1] - alpha  # noqa: E731
    return float(brentq(error, 1.5, 5))


def obrien_fleming_bounds(looks: int, alpha: float = 0.05) -> np.ndarray:
    """Ngưỡng O'Brien-Fleming: rất chặt lúc đầu, gần ngưỡng thường ở lần cuối."""
    shape = np.sqrt(looks / np.arange(1, looks + 1))
    c = brentq(lambda c: crossing_probability(c * shape)[-1] - alpha, 1.5, 5)
    return c * shape


def mixture_ratio(diff: np.ndarray, variance: np.ndarray, tau: float) -> np.ndarray:
    """Tỉ số hợp lý trộn chuẩn N(0, tau^2) cho hiệu ước lượng có phương sai ``variance``."""
    v, t2 = np.asarray(variance, float), tau**2
    return np.sqrt(v / (v + t2)) * np.exp(t2 * np.asarray(diff) ** 2 / (2 * v * (v + t2)))


def always_valid_p(diff: np.ndarray, variance: np.ndarray, tau: float) -> np.ndarray:
    """p-value luôn hợp lệ theo thời gian; chỉ có thể giảm."""
    return np.minimum(1, 1 / np.maximum.accumulate(mixture_ratio(diff, variance, tau), axis=-1))


def always_valid_radius(variance: np.ndarray, tau: float, alpha: float = 0.05) -> np.ndarray:
    """Nửa độ rộng của chuỗi khoảng tin cậy hợp lệ ở mọi thời điểm."""
    v, t2 = np.asarray(variance, float), tau**2
    return np.sqrt(v * (v + t2) / t2 * (2 * np.log(1 / alpha) + np.log((v + t2) / v)))


def running_difference(
    rng: np.random.Generator, sims: int, looks: int, per_look: int, effect: float = 0.0, sd=1.0
) -> tuple[np.ndarray, np.ndarray]:
    """Hiệu trung bình tích lũy (sims, looks) và phương sai của nó ở mỗi lần nhìn."""
    n = per_look * np.arange(1, looks + 1)
    step = rng.normal(per_look * effect, sd * np.sqrt(2 * per_look), size=(sims, looks))
    return step.cumsum(axis=1) / n, 2 * sd**2 / n
