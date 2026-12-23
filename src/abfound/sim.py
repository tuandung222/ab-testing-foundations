"""Bộ mô phỏng: sinh dữ liệu mà ta biết trước hiệu ứng thật."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class UserData:
    """``pre`` là metric trước thí nghiệm, ``treated`` là nhóm, ``y`` là metric trong thí nghiệm."""

    pre: np.ndarray
    treated: np.ndarray
    y: np.ndarray


def assign(rng: np.random.Generator, n: int, share: float = 0.5) -> np.ndarray:
    """Chia nhóm hoàn toàn ngẫu nhiên với số người mỗi nhóm cố định."""
    treated = np.zeros(n, dtype=bool)
    treated[: round(n * share)] = True
    return rng.permutation(treated)


def users(
    rng: np.random.Generator,
    n: int,
    effect: float = 0.0,
    mean: float = 10.0,
    sd: float = 4.0,
    corr: float = 0.7,
) -> UserData:
    """Metric trước và trong thí nghiệm có tương quan ``corr``; hiệu ứng cộng đều cho mọi người."""
    pre, noise = rng.normal(size=(2, n))
    y = corr * pre + np.sqrt(1 - corr**2) * noise
    treated = assign(rng, n)
    return UserData(mean + sd * pre, treated, mean + sd * y + effect * treated)


def revenue(rng: np.random.Generator, n: int, buy_rate: float = 0.05) -> np.ndarray:
    """Doanh thu mỗi người: đa số bằng 0, số còn lại có đuôi dài."""
    return np.where(rng.random(n) < buy_rate, rng.lognormal(3.0, 1.2, n), 0.0)


def page_views(
    rng: np.random.Generator, n: int, lift: float = 0.0, mean_views: float = 8.0
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Trả về (nhóm, số lượt xem, số lượt nhấp) theo người. Mỗi người có tỉ lệ nhấp riêng."""
    treated = assign(rng, n)
    views = 1 + rng.poisson(rng.gamma(1.0, mean_views - 1, n))
    rate = np.clip(rng.beta(1.0, 9.0, n) + lift * treated, 0, 1)
    return treated, views, rng.binomial(views, rate)
