import numpy as np
from scipy.stats import chi2_contingency, norm

from abfound.design import variant
from abfound.stats import decision_levels, power, sample_size


def test_B1_1_doi_moi_metric_dat_khong_can_chia_alpha(rng):
    # Metric đầu nằm đúng ở biên vi phạm, các metric khác rất tốt; mọi mức tương quan.
    crit = norm.ppf(0.95)
    for rho in (0.0, 0.5, 0.95):
        shared = rng.normal(size=(400_000, 1))
        z = np.sqrt(rho) * shared + np.sqrt(1 - rho) * rng.normal(size=(400_000, 5))
        z[:, 1:] += 10
        assert (z > crit).all(axis=1).mean() < 0.052


def test_B1_2_luc_cua_ca_luat(rng):
    alpha_s, beta_each = decision_levels(success=1, guardrail=4)
    assert alpha_s == 0.05 and np.isclose(beta_each, 0.04)
    for each, floor in ((0.2, 0.0), (beta_each, 0.8)):
        passed = (rng.random((200_000, 5)) > each).all(axis=1).mean()
        assert passed >= max(floor, 1 - 5 * each) - 0.005
        if each == 0.2:
            assert np.isclose(passed, 0.8**5, atol=0.005)


def test_B2_1_co_mau_dat_dung_luc(rng):
    n = sample_size(sd=2.0, effect=0.3)
    z = rng.normal(0.3 / (2 * np.sqrt(2 / n)), 1, 400_000)
    assert abs((np.abs(z) > norm.ppf(0.975)).mean() - 0.8) < 0.003
    for a in (0.01, 0.05, 0.2):
        got = power(2.0, 0.3, sample_size(2.0, 0.3, a, 0.8), a)
        assert 0.8 <= got <= 0.8 + a / 2 + 1e-3
    assert abs(n / (16 * 4 / 0.09) - 1) < 0.03


def test_B2_2_cai_gia_cua_do_nhay():
    base = sample_size(1, 0.02)
    assert np.isclose(sample_size(1, 0.01) / base, 4, rtol=1e-3)
    assert np.isclose(sample_size(np.sqrt(0.5), 0.02) / base, 0.5, rtol=1e-3)


def test_B3_1_hai_lop_doc_lap(rng):
    n, r = 400_000, 0.3
    d, g = rng.random(n) < 0.5, rng.random(n) < r
    for interaction in (0.0, 0.8):
        y = 0.2 * d + 0.5 * g + interaction * (d & g) + rng.normal(size=n)
        expected = (1 - r) * 0.2 + r * (0.2 + interaction)
        assert np.isclose(y[d].mean() - y[~d].mean(), expected, atol=0.015)


def test_B3_1_ham_bam_cho_hai_lop_doc_lap():
    table = np.zeros((2, 2))
    for i in range(20_000):
        table["AB".index(variant(f"u{i}", "x")), "AB".index(variant(f"u{i}", "y"))] += 1
    assert chi2_contingency(table).pvalue > 0.001
    assert abs(table[1].sum() / table.sum() - 0.5) < 0.015
