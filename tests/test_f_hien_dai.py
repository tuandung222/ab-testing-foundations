import numpy as np
import pytest

from abfound.ranking import team_draft, thompson


def test_F1_1_loi_ich_so_trong_cung_nguoi(rng):
    n, su, se, sims = 200, 2.0, 1.0, 20_000
    u = rng.normal(0, su, (sims, n))
    e1, e0 = rng.normal(0, se, (2, sims, n))
    half = n // 2
    ab = (u + e1)[:, :half].mean(axis=1) - (u + e0)[:, half:].mean(axis=1)
    within = (e1 - e0).mean(axis=1)
    assert ab.var() / within.var() == pytest.approx(2 * (1 + su**2 / se**2), rel=0.05)


def test_F1_2_chech_do_lay_mau_thich_nghi(rng):
    first = rng.normal(size=(2, 4_000_000))
    extra = rng.normal(size=first.shape[1])
    lead = first[0] > first[1]
    mean0 = np.where(lead, (first[0] + extra) / 2, first[0])
    assert mean0.mean() == pytest.approx(-1 / (4 * np.sqrt(np.pi)), abs=0.002)


def test_team_draft_cong_bang(rng):
    a, b = list(range(10)), list(range(10))[::-1]
    first = [team_draft(rng, a, b, 6)[1][0] for _ in range(4000)]
    assert np.mean(np.array(first) == "A") == pytest.approx(0.5, abs=0.03)
    merged, team = team_draft(rng, a, b, 6)
    assert len(set(merged)) == 6 and team.count("A") == 3


def test_thompson_don_luu_luong_ve_nhanh_tot(rng):
    pulls = np.mean([thompson(rng, [0.05, 0.15], 1000)[1] for _ in range(50)], axis=0)
    assert pulls[1] > 0.75 * 1000


def test_F2_1_nhieu_cau_hoi_hon_nhieu_lan_sinh(rng):
    sp2, sg2, sims = 0.16, 0.04, 20_000
    var = {}
    for n, k in ((200, 1), (20, 10)):
        p = rng.normal(0, np.sqrt(sp2), (sims, n))
        g = rng.normal(0, np.sqrt(sg2 / k), (sims, n))
        var[k] = (p + g).mean(axis=1).var()
        assert var[k] == pytest.approx(sp2 / n + sg2 / (n * k), rel=0.05)
    assert var[1] < var[10]


def test_F2_2_bo_cham_co_loi(rng):
    n, s, c = 2_000_000, 0.9, 0.7

    def judged(rate):
        good = rng.random(n) < rate
        return np.where(good, rng.random(n) < s, rng.random(n) > c).mean()

    assert judged(0.6) - judged(0.5) == pytest.approx((s + c - 1) * 0.1, abs=0.003)


def test_F2_1_ap_dung_cho_hieu_cua_hai_prompt(rng):
    sq2, sg2, sims = 0.04, 0.04, 20_000
    for n, k in ((200, 1), (20, 10)):
        better = rng.normal(0, np.sqrt(sq2), (sims, n))
        noise = rng.normal(0, np.sqrt(2 * sg2 / k), (sims, n))
        got = (better + noise).mean(axis=1).var()
        assert got == pytest.approx(sq2 / n + 2 * sg2 / (n * k), rel=0.05)
