from itertools import combinations

import numpy as np
from scipy.stats import kstest, norm, skew

from abfound.sim import assign, revenue, users
from abfound.stats import diff_in_means, false_positive_risk


def all_estimates(y0, y1, n1):
    """Hiệu trung bình với mọi cách chia nhóm có thể."""
    out = []
    for chosen in combinations(range(len(y0)), n1):
        t = np.isin(np.arange(len(y0)), chosen)
        out.append(y1[t].mean() - y0[~t].mean())
    return np.array(out)


def test_A1_1_phan_ra_chech_chon_loc(rng):
    y0 = rng.normal(size=10_000)
    y1 = y0 + 0.5 + rng.normal(size=10_000)
    d = y0 + rng.normal(size=10_000) > 0
    observed = y1[d].mean() - y0[~d].mean()
    att, bias = (y1 - y0)[d].mean(), y0[d].mean() - y0[~d].mean()
    assert np.isclose(observed, att + bias)
    assert bias > 0.5


def test_A1_2_khong_chech_tren_moi_cach_chia(rng):
    y0, y1 = rng.lognormal(size=(2, 9))
    assert np.isclose(all_estimates(y0, y1, 4).mean(), (y1 - y0).mean())


def test_A2_1_phuong_sai_neyman(rng):
    y0, y1 = rng.lognormal(size=(2, 10))
    n1, n0 = 4, 6
    v1, v0, vt = (x.var(ddof=1) for x in (y1, y0, y1 - y0))
    assert np.isclose(all_estimates(y0, y1, n1).var(), v1 / n1 + v0 / n0 - vt / 10)


def test_A2_2_do_lech_cua_trung_binh(rng):
    n = 25
    means = rng.exponential(size=(2, 400_000, n)).mean(axis=2)
    assert np.isclose(skew(means[0]), 2 / np.sqrt(n), atol=0.03)
    assert abs(skew(means[0] - means[1])) < 0.02


def test_A2_2_chia_lech_lam_hong_xap_xi_chuan(rng):
    def rejections(n_b, n_a, sims=1500):
        hits = 0
        for _ in range(sims):
            y = revenue(rng, n_a + n_b)
            hits += diff_in_means(y, np.arange(n_a + n_b) < n_b).p_value < 0.05
        return hits / sims

    assert rejections(1000, 1000) < 0.06
    assert rejections(100, 5000) > 0.15


def test_A3_1_p_value_phan_phoi_deu(rng):
    p = []
    for _ in range(3000):
        d = users(rng, 400)
        p.append(diff_in_means(d.y, d.treated).p_value)
    assert kstest(p, "uniform").pvalue > 0.001
    assert abs(np.mean(np.array(p) < 0.05) - 0.05) < 0.015


def test_A3_2_doi_ngau_va_do_phu(rng):
    covered = 0
    for _ in range(2000):
        d = users(rng, 400, effect=1.0)
        r = diff_in_means(d.y, d.treated)
        low, high = r.interval()
        inside = low <= 1.0 <= high
        assert inside == (2 * norm.sf(abs(r.diff - 1.0) / r.se) >= 0.05)
        covered += inside
    assert abs(covered / 2000 - 0.95) < 0.015


def test_A4_1_rui_ro_duong_tinh_gia(rng):
    n, rate, shift = 1_000_000, 0.1, norm.ppf(0.975) + norm.ppf(0.8)
    works = rng.random(n) < rate
    win = works * shift + rng.normal(size=n) > norm.ppf(0.975)
    assert np.isclose((~works[win]).mean(), false_positive_risk(rate), atol=0.005)


def test_A4_1_khop_voi_bang_trong_slide():
    table = {0.33: 0.059, 0.15: 0.150, 0.10: 0.220, 0.08: 0.264}
    for rate, risk in table.items():
        assert abs(false_positive_risk(rate) - risk) < 0.002


def test_chia_nhom_giu_dung_ti_le(rng):
    assert assign(rng, 1000, 0.1).sum() == 100
