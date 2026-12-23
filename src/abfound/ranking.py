"""Interleaving và bandit."""

from __future__ import annotations

import numpy as np


def team_draft(rng: np.random.Generator, a: list, b: list, k: int) -> tuple[list, list]:
    """Trộn hai danh sách xếp hạng. Trả về (danh sách trộn, đội sở hữu từng vị trí)."""
    merged, team = [], []
    queues = {"A": list(a), "B": list(b)}
    while len(merged) < k:
        for side in rng.permutation(["A", "B"]):
            item = next((x for x in queues[side] if x not in merged), None)
            if item is not None and len(merged) < k:
                merged.append(item)
                team.append(str(side))
        if all(x in merged for q in queues.values() for x in q):
            break
    return merged, team


def thompson(rng: np.random.Generator, rates: list[float], steps: int) -> tuple[np.ndarray, ...]:
    """Thompson sampling cho metric nhị phân. Trả về (số lần thắng, số lần chọn) của mỗi nhánh."""
    wins, pulls = np.zeros(len(rates)), np.zeros(len(rates))
    for _ in range(steps):
        arm = int(np.argmax(rng.beta(1 + wins, 1 + pulls - wins)))
        pulls[arm] += 1
        wins[arm] += rng.random() < rates[arm]
    return wins, pulls
