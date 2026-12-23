"""Chấm kata. Mặc định chấm ``bai_lam.py``.

``AB_SOLUTIONS=1 uv run pytest katas`` chấm lời giải tham khảo, dùng để kiểm tra chính bộ test.
"""

import importlib
import os

import numpy as np
import pytest

from abfound.sequential import running_difference
from abfound.sim import page_views, revenue, users

NAME = "katas.solutions.bai_mau" if os.environ.get("AB_SOLUTIONS") else "katas.bai_lam"
sol = importlib.import_module(NAME)


@pytest.fixture
def rng():
    return np.random.default_rng(7)


def run(fn, *args):
    try:
        return fn(*args)
    except NotImplementedError:
        pytest.skip("chưa làm")


def test_kata_1(rng):
    estimates, errors = [], []
    for _ in range(1500):  # hai nhóm khác cỡ và khác phương sai
        y = np.concatenate([rng.normal(0, 3, 100), rng.normal(0, 1, 900)])
        t = np.arange(1000) < 100
        errors.append(run(sol.kata_1_standard_error, y, t))
        estimates.append(y[t].mean() - y[~t].mean())
    assert np.mean(errors) == pytest.approx(np.std(estimates), rel=0.06)
    revenue_y = revenue(rng, 1000)
    base = run(sol.kata_1_standard_error, revenue_y, t)
    assert run(sol.kata_1_standard_error, 5 + 2 * revenue_y, t) == pytest.approx(2 * base)


def test_kata_2():
    n = run(sol.kata_2_sample_size, 1.0, 0.1, 0.05, 0.8)
    assert n == 1570
    assert run(sol.kata_2_sample_size, 3.0, 0.3, 0.05, 0.8) == n
    assert run(sol.kata_2_sample_size, 1.0, 0.1, 0.01, 0.9) == 2976


def test_kata_3():
    ids = [f"user-{i}" for i in range(20_000)]
    one = [run(sol.kata_3_assign, u, "a", 0.2) for u in ids]
    two = [run(sol.kata_3_assign, u, "b", 0.2) for u in ids]
    assert one == [run(sol.kata_3_assign, u, "a", 0.2) for u in ids], "phải ổn định"
    assert set(one) == {"A", "B"}
    x, y = np.array(one) == "B", np.array(two) == "B"
    assert x.mean() == pytest.approx(0.2, abs=0.012)
    assert y[x].mean() == pytest.approx(0.2, abs=0.03), "hai lớp phải độc lập"
    grown = np.array([run(sol.kata_3_assign, u, "a", 0.5) for u in ids]) == "B"
    assert grown[x].all(), "tăng tỉ lệ thì người đang ở B phải ở lại B"


def test_kata_4():
    assert run(sol.kata_4_srm, [501_000, 498_000], [1, 1]) == pytest.approx(0.00269, abs=1e-4)
    assert run(sol.kata_4_srm, [100, 200, 300], [1, 2, 3]) == pytest.approx(1)
    assert run(sol.kata_4_srm, [330, 330, 420], [1, 1, 1]) == pytest.approx(0.00055, abs=1e-4)


def test_kata_5(rng):
    for looks, expected in ((1, 0.05), (5, 0.142), (20, 0.248)):
        got = run(sol.kata_5_peeking_rate, rng, looks, 40_000)
        assert got == pytest.approx(expected, abs=0.012)


def test_kata_6(rng):
    ratios, errors = [], []
    for _ in range(2000):
        _, views, clicks = page_views(rng, 800)
        errors.append(run(sol.kata_6_ratio_se, clicks, views))
        ratios.append(clicks.sum() / views.sum())
    assert np.mean(errors) == pytest.approx(np.std(ratios), rel=0.07)


def test_kata_7(rng):
    d = users(rng, 50_000, corr=0.8)
    out = run(sol.kata_7_cuped, d.y, d.pre)
    assert out.mean() == pytest.approx(d.y.mean())
    assert out.var() / d.y.var() == pytest.approx(1 - 0.8**2, abs=0.02)
    assert abs(np.corrcoef(out, d.pre)[0, 1]) < 1e-8


def test_kata_8(rng):
    diff, var = running_difference(rng, 4000, 100, 50)
    p = np.array([run(sol.kata_8_always_valid, row, var, 0.1) for row in diff])
    assert (np.diff(p, axis=1) <= 0).all() and p.max() <= 1
    assert (p[:, -1] < 0.05).mean() < 0.05
    diff, var = running_difference(rng, 500, 100, 50, effect=0.2)
    p = np.array([run(sol.kata_8_always_valid, row, var, 0.1) for row in diff])
    assert (p[:, -1] < 0.05).mean() > 0.95
