import numpy as np
import pytest
from scipy.stats import norm

from abfound.sequential import (
    always_valid_p,
    always_valid_radius,
    constant_bound,
    crossing_probability,
    mixture_ratio,
    obrien_fleming_bounds,
    running_difference,
)
from abfound.stats import benjamini_hochberg, shrink, winner_mean


def test_D1_1_xem_khong_gioi_han(rng):
    # Quá trình với cỡ mẫu nhân đôi: Z_k = (Z_{k-1} + W) / sqrt(2)
    c, sims = 1.96, 100_000
    rho = 2 * norm.sf(c * np.sqrt(2))
    z = rng.normal(size=sims)
    alive = np.abs(z) <= c
    for k in range(2, 60):
        z = (z + rng.normal(size=sims)) / np.sqrt(2)
        alive &= np.abs(z) <= c
        assert alive.mean() <= (1 - rho) ** (k - 1)
    assert alive.mean() < 0.25


def test_D1_1_bang_bao_dong_gia(rng):
    expected = {1: 0.05, 2: 0.083, 5: 0.142, 10: 0.193, 20: 0.248}
    for looks, value in expected.items():
        assert crossing_probability(np.full(looks, 1.96))[-1] == pytest.approx(value, abs=0.001)
    diff, var = running_difference(rng, 200_000, 10, 50)
    simulated = (np.abs(diff / np.sqrt(var)) > 1.96).any(axis=1).mean()
    assert simulated == pytest.approx(0.193, abs=0.004)


def test_D2_1_bat_dang_thuc_ville(rng):
    diff, var = running_difference(rng, 20_000, 500, 20)
    ratio = mixture_ratio(diff, var, tau=0.1)
    for alpha in (0.01, 0.05, 0.2):
        assert (ratio >= 1 / alpha).any(axis=1).mean() <= alpha + 0.002


def test_D2_2_ti_so_tron_co_ky_vong_mot():
    # Tích phân số theo phân phối của D_n dưới H0.
    for v in (0.5, 0.05, 0.002):
        d = np.linspace(-25, 25, 400_001) * np.sqrt(v)
        density = norm.pdf(d, 0, np.sqrt(v))
        total = (mixture_ratio(d, v, 0.1) * density).sum() * (d[1] - d[0])
        assert total == pytest.approx(1, abs=1e-6)


def test_D2_2_khoang_chua_hieu_ung_that_o_moi_thoi_diem(rng):
    diff, var = running_difference(rng, 20_000, 200, 50, effect=0.1)
    radius = always_valid_radius(var, 0.1)
    assert (np.abs(diff - 0.1) <= radius).all(axis=1).mean() >= 0.95
    p = always_valid_p(diff, var, 0.1)
    crossed = np.logical_or.accumulate(np.abs(diff) >= radius, axis=1)
    assert np.array_equal(p <= 0.05, crossed)


def test_nguong_theo_nhom_giu_dung_muc():
    assert constant_bound(5) == pytest.approx(2.413, abs=0.002)
    assert obrien_fleming_bounds(5) == pytest.approx([4.56, 3.23, 2.63, 2.28, 2.04], abs=0.01)
    drift = norm.ppf(0.975) + norm.ppf(0.8)
    assert crossing_probability(obrien_fleming_bounds(5), drift)[-1] == pytest.approx(
        0.79, abs=0.01
    )
    assert crossing_probability(np.full(5, constant_bound(5)), drift)[-1] == pytest.approx(
        0.71, abs=0.01
    )


def test_D3_1_bh_kiem_soat_fdr(rng):
    m, m0, q, sims = 20, 15, 0.1, 20_000
    z = rng.normal(size=(sims, m))
    z[:, m0:] += 3
    p = 2 * norm.sf(np.abs(z))
    share = []
    for row in p:
        hit = benjamini_hochberg(row, q)
        share.append(hit[:m0].sum() / max(hit.sum(), 1))
    assert np.mean(share) == pytest.approx(m0 / m * q, abs=0.005)


def test_D3_2_uoc_luong_sau_chon_loc(rng):
    for effect in (0.0, 1.0, 2.8):
        est = rng.normal(effect, 1, 2_000_000)
        assert est[est > norm.ppf(0.975)].mean() == pytest.approx(winner_mean(effect, 1), abs=0.01)
    assert winner_mean(0, 1) == pytest.approx(2.34, abs=0.005)


def test_D3_3_co_uoc_luong_khong_doi_khi_chon(rng):
    true = rng.normal(0, 0.5, 2_000_000)
    est = true + rng.normal(0, 0.6, true.size)
    for keep in (est > -9, est > 1.96 * 0.6):
        assert shrink(est[keep], 0.6, 0.5).mean() == pytest.approx(true[keep].mean(), abs=0.005)
