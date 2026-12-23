import numpy as np
from scipy.stats import norm

from abfound.sim import page_views, users
from abfound.stats import cuped, diff_in_means, ratio_metric, ratio_test, srm_p_value


def test_C1_1_chi_binh_phuong_bang_z_binh_phuong():
    for b, n, r in ((498_000, 999_000, 0.5), (19_600, 200_000, 0.1)):
        z = (b / n - r) / np.sqrt(r * (1 - r) / n)
        assert np.isclose(srm_p_value([b, n - b], [r, 1 - r]), 2 * norm.sf(abs(z)))


def test_C1_2_chech_do_mat_nguoi(rng):
    n, q = 2_000_000, 0.02
    lost = rng.random(n) < q
    y = np.where(lost, 5.0, (1 - 5 * q) / (1 - q)) + rng.normal(0, 0.5, n)  # trung bình chung 1
    a, b = np.arange(n) % 2 == 0, (np.arange(n) % 2 == 1) & ~lost
    assert np.isclose(y[b].mean() - y[a].mean(), q / (1 - q) * (1 - 5.0), atol=0.004)


def test_C2_1_hieu_ung_thiet_ke(rng):
    m, k, rho = 8, 50, 0.3
    person = rng.normal(0, np.sqrt(rho), (40_000, k, 1))
    y = person + rng.normal(0, np.sqrt(1 - rho), (40_000, k, m))
    assert np.isclose(y.mean(axis=(1, 2)).var(), (1 + (m - 1) * rho) / (k * m), rtol=0.03)


def test_C2_2_phuong_sai_cua_ti_so(rng):
    runs = []
    for _ in range(3000):
        _, views, clicks = page_views(rng, 1000)
        runs.append(ratio_metric(clicks, views))
    ratio, se = np.array(runs).T
    assert np.isclose(se.mean(), ratio.std(), rtol=0.05)


def test_C2_2_cong_thuc_nhi_thuc_bao_dong_gia_nhieu(rng):
    naive = delta = 0
    for _ in range(1500):
        t, views, clicks = page_views(rng, 1000)
        r = ratio_test(clicks, views, t)
        p = clicks.sum() / views.sum()
        se = np.sqrt(p * (1 - p) * (1 / views[t].sum() + 1 / views[~t].sum()))
        naive, delta = naive + (abs(r.diff / se) > 1.96), delta + (r.p_value < 0.05)
    assert naive / 1500 > 0.13
    assert abs(delta / 1500 - 0.05) < 0.02


def test_C3_1_cuped_khong_chech_va_giam_phuong_sai(rng):
    raw, adj = [], []
    for _ in range(3000):
        d = users(rng, 500, effect=0.5, corr=0.7)
        raw.append(diff_in_means(d.y, d.treated).diff)
        adj.append(diff_in_means(cuped(d.y, d.pre), d.treated).diff)
    assert abs(np.mean(adj) - 0.5) < 0.02
    assert np.isclose(np.var(adj) / np.var(raw), 1 - 0.7**2, atol=0.04)


def test_C3_1_theta_toi_uu(rng):
    d = users(rng, 5000)
    best = np.cov(d.y, d.pre)[0, 1] / d.pre.var(ddof=1)
    for theta in (best - 0.1, best + 0.1, 0, 1):
        assert (d.y - theta * d.pre).var() > cuped(d.y, d.pre).var()


def test_C3_2_dieu_chinh_sai_bien(rng):
    n, theta, shift = 1_000_000, 0.8, 0.3
    d = users(rng, n, effect=0.5)
    after = d.pre + shift * d.treated
    got = diff_in_means(d.y - theta * after, d.treated).diff
    assert np.isclose(got, 0.5 - theta * shift, atol=0.03)
