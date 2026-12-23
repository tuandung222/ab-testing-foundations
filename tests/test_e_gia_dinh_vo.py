import numpy as np
import pytest

from abfound.interference import network, network_outcome, shared_budget, switchback


def test_E1_1_chia_theo_cum(rng):
    cluster, friends = network(rng, 400, 50, purity=0.7)
    # Bạn "ngoài cụm" được chọn từ mọi người nên đôi khi vẫn cùng cụm: đo kappa trực tiếp.
    kappa = (cluster[friends] == cluster[:, None]).mean()
    user, group = [], []
    for _ in range(300):
        for out, w in (
            (user, rng.random(len(cluster)) < 0.5),
            (group, (rng.random(400) < 0.5)[cluster]),
        ):
            y = network_outcome(rng, w, friends, 1.0, 2.0)
            out.append(y[w].mean() - y[~w].mean())
    assert np.mean(user) == pytest.approx(1.0, abs=0.02)
    assert np.mean(group) == pytest.approx(1.0 + kappa * 2.0, abs=0.02)


def test_E2_1_ngan_sach_dung_chung():
    budget, n, r = 1e6, 1000, 1.2
    naive, true = shared_budget(budget, n, r)
    assert naive == pytest.approx(2 * budget / n * (r - 1) / (r + 1))
    assert true == 0
    control = budget / (n / 2 * (1 + r))
    assert naive / control == pytest.approx(0.2)


def test_E2_2_chech_do_con_sot(rng):
    for length in (4, 10, 40):
        runs = [switchback(rng, 200, length, carry=2, effect=1.0) for _ in range(3000)]
        assert np.mean(runs) == pytest.approx(1 - 2 / length, abs=0.02)


def test_E3_1_giai_doan_sau_do_phan_da_hoc(rng):
    n, learned, current = 1_000_000, -0.2, 0.5
    history = rng.random(n) < 0.5
    base = rng.normal(size=n)
    during = base + current * history
    after = base + learned * history + rng.normal(size=n)
    assert during[history].mean() - during[~history].mean() == pytest.approx(current, abs=0.01)
    assert after[history].mean() - after[~history].mean() == pytest.approx(learned, abs=0.01)


def test_E3_2_metric_thay_the(rng):
    n = 1_000_000
    w = rng.random(n) < 0.5
    s = 0.4 * w + rng.normal(size=n)
    for eta in (0.0, -0.7):
        y = np.sin(s) + eta * w + rng.normal(size=n)
        truth = y[w].mean() - y[~w].mean()
        proxy = np.sin(s)[w].mean() - np.sin(s)[~w].mean()
        assert truth - proxy == pytest.approx(eta, abs=0.01)
