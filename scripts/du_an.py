"""Sinh dữ liệu cho dự án tổng hợp. Chạy: ``uv run python scripts/du_an.py``.

Đọc file này sẽ lộ đáp án. Hãy phân tích ``du-an.csv`` trước.
"""

import csv
from pathlib import Path

import numpy as np

DEVICES = np.array(["ios", "android", "android-cu"])


def generate(seed: int = 2026, n: int = 80_000) -> dict[str, np.ndarray]:
    rng = np.random.default_rng(seed)
    device = rng.choice(3, n, p=[0.35, 0.50, 0.15])
    treated = rng.random(n) < 0.5
    activity = rng.normal(size=n)
    level = np.array([50.0, 46.0, 40.0])[device]
    before = np.maximum(0, level + 20 * (0.8 * activity + 0.6 * rng.normal(size=n)))
    minutes = np.maximum(
        0, level + 20 * (0.8 * activity + 0.6 * rng.normal(size=n)) + 1.0 * treated
    )
    load = rng.gamma(9.0, np.array([80.0, 100.0, 160.0])[device] / 9) + 15 * treated
    # Ứng dụng bản B hay treo trên máy cũ, trước khi kịp gửi log. Người học nhiều gặp nhiều hơn.
    crash = treated & (device == 2) & (rng.random(n) < 0.25 / (1 + np.exp(-2 * activity)))
    keep = ~crash
    return {
        "nguoi_dung": np.arange(n)[keep],
        "nhom": np.where(treated, "B", "A")[keep],
        "thiet_bi": DEVICES[device][keep],
        "ngay_vao": rng.integers(1, 15, n)[keep],
        "phut_hoc_truoc": before[keep].round(1),
        "phut_hoc": minutes[keep].round(1),
        "thoi_gian_tai_ms": load[keep].round(0),
    }


if __name__ == "__main__":
    data = generate()
    path = Path(__file__).resolve().parents[1] / "du-an.csv"
    with path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(data)
        writer.writerows(zip(*data.values(), strict=True))
    print("Đã ghi", path, "gồm", len(data["nhom"]), "người")
