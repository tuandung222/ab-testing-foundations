"""Các phép tính thống kê dùng trong bài giảng, viết để đọc."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.stats import chi2, norm


@dataclass
class Result:
    diff: float
    se: float

    @property
    def z(self) -> float:
        return self.diff / self.se

    @property
    def p_value(self) -> float:
        return float(2 * norm.sf(abs(self.z)))

    def interval(self, alpha: float = 0.05) -> tuple[float, float]:
        half = norm.ppf(1 - alpha / 2) * self.se
        return self.diff - half, self.diff + half


def diff_in_means(y: np.ndarray, treated: np.ndarray) -> Result:
    """Hiệu trung bình hai nhóm với sai số chuẩn không giả định phương sai bằng nhau."""
    a, b = y[treated], y[~treated]
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    return Result(float(a.mean() - b.mean()), float(se))


def sample_size(sd: float, effect: float, alpha: float = 0.05, power: float = 0.8) -> int:
    """Số người mỗi nhóm để phát hiện chênh lệch tuyệt đối ``effect``, kiểm định hai phía."""
    z = norm.ppf(1 - alpha / 2) + norm.ppf(power)
    return int(np.ceil(2 * (z * sd / effect) ** 2))


def power(sd: float, effect: float, n: int, alpha: float = 0.05) -> float:
    """Lực kiểm định hai phía với ``n`` người mỗi nhóm."""
    shift, crit = effect / (sd * np.sqrt(2 / n)), norm.ppf(1 - alpha / 2)
    return float(norm.sf(crit - shift) + norm.cdf(-crit - shift))


def false_positive_risk(success_rate: float, alpha: float = 0.05, power: float = 0.8) -> float:
    """Xác suất không có hiệu ứng khi đã thấy kết quả dương có ý nghĩa (chỉ tính phía dương)."""
    false = alpha / 2 * (1 - success_rate)
    return false / (false + power * success_rate)


def srm_p_value(counts: list[int], ratio: list[float]) -> float:
    """Kiểm định chi bình phương cho tỉ lệ chia nhóm dự kiến."""
    counts, ratio = np.asarray(counts, float), np.asarray(ratio, float)
    expected = counts.sum() * ratio / ratio.sum()
    return float(chi2.sf(((counts - expected) ** 2 / expected).sum(), len(counts) - 1))


def ratio_metric(total: np.ndarray, count: np.ndarray) -> tuple[float, float]:
    """Tỉ số tổng(total)/tổng(count) và sai số chuẩn theo phương pháp delta."""
    r = total.sum() / count.sum()
    residual = total - r * count
    return float(r), float(residual.std(ddof=1) / count.mean() / np.sqrt(len(total)))


def ratio_test(total: np.ndarray, count: np.ndarray, treated: np.ndarray) -> Result:
    (ra, sa), (rb, sb) = (ratio_metric(total[g], count[g]) for g in (treated, ~treated))
    return Result(ra - rb, float(np.hypot(sa, sb)))


def cuped(y: np.ndarray, pre: np.ndarray) -> np.ndarray:
    """Trừ khỏi ``y`` phần dự đoán được từ dữ liệu trước thí nghiệm."""
    theta = np.cov(y, pre)[0, 1] / pre.var(ddof=1)
    return y - theta * (pre - pre.mean())


def benjamini_hochberg(p_values: np.ndarray, q: float = 0.05) -> np.ndarray:
    """Mảng bool: giả thuyết nào bị bác bỏ khi giữ FDR ở mức ``q``."""
    p = np.asarray(p_values)
    order = np.argsort(p)
    passed = p[order] <= q * np.arange(1, len(p) + 1) / len(p)
    keep = np.zeros(len(p), dtype=bool)
    if passed.any():
        keep[order[: np.flatnonzero(passed)[-1] + 1]] = True
    return keep


def winner_mean(effect: float, se: float, alpha: float = 0.05) -> float:
    """Kỳ vọng của ước lượng khi chỉ giữ các kết quả dương có ý nghĩa."""
    a = norm.ppf(1 - alpha / 2) - effect / se
    return float(effect + se * norm.pdf(a) / norm.sf(a))


def shrink(estimate: float, se: float, prior_sd: float) -> float:
    """Trung bình hậu nghiệm khi hiệu ứng thật theo N(0, prior_sd^2)."""
    return estimate * prior_sd**2 / (prior_sd**2 + se**2)


def decision_levels(
    success: int, guardrail: int, alpha: float = 0.05, beta: float = 0.2
) -> tuple[float, float]:
    """(alpha cho mỗi metric thành công, beta cho mỗi kiểm định) khi luật triển khai là
    ít nhất một metric thành công thắng và mọi metric bảo vệ đạt không thua kém."""
    return alpha / success, beta / (guardrail + 1)
