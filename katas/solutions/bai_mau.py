"""Lời giải tham khảo cho ``katas/bai_lam.py``. Chỉ mở sau khi đã tự làm."""

from __future__ import annotations

import hashlib

import numpy as np
from scipy.stats import chi2, norm


def kata_1_standard_error(y, treated):
    b, a = y[treated], y[~treated]
    return np.sqrt(b.var(ddof=1) / len(b) + a.var(ddof=1) / len(a))


def kata_2_sample_size(sd, effect, alpha, power):
    z = norm.ppf(1 - alpha / 2) + norm.ppf(power)
    return int(np.ceil(2 * (z * sd / effect) ** 2))


def kata_3_assign(user_id, layer, share):
    digest = hashlib.sha256(f"{layer}:{user_id}".encode()).digest()
    return "B" if int.from_bytes(digest[:8], "big") / 2**64 < share else "A"


def kata_4_srm(counts, ratio):
    counts, ratio = np.asarray(counts, float), np.asarray(ratio, float)
    expected = counts.sum() * ratio / ratio.sum()
    return float(chi2.sf(((counts - expected) ** 2 / expected).sum(), len(counts) - 1))


def kata_5_peeking_rate(rng, looks, sims):
    z = rng.normal(size=(sims, looks)).cumsum(axis=1) / np.sqrt(np.arange(1, looks + 1))
    return (np.abs(z) > norm.ppf(0.975)).any(axis=1).mean()


def kata_6_ratio_se(total, count):
    residual = total - total.sum() / count.sum() * count
    return residual.std(ddof=1) / count.mean() / np.sqrt(len(total))


def kata_7_cuped(y, pre):
    theta = np.cov(y, pre)[0, 1] / pre.var(ddof=1)
    return y - theta * (pre - pre.mean())


def kata_8_always_valid(diff, variance, tau):
    v, t2 = np.asarray(variance, float), tau**2
    ratio = np.sqrt(v / (v + t2)) * np.exp(t2 * np.asarray(diff) ** 2 / (2 * v * (v + t2)))
    return np.minimum(1, 1 / np.maximum.accumulate(ratio))
