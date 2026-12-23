"""Vẽ các hình trong bài giảng. Chạy: ``uv run python scripts/ve_hinh.py``."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from abfound.sequential import always_valid_radius, crossing_probability
from abfound.stats import sample_size

OUT = Path(__file__).resolve().parents[1] / "docs" / "assets"
BLUE, ORANGE = "#257de0", "#f47230"
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update(
    {
        "svg.hashsalt": "abfound",
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 10.5,
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#bbbbbb",
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": INK,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        "lines.linewidth": 2,
        "lines.solid_capstyle": "round",
        "legend.frameon": False,
    }
)


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def co_mau() -> None:
    lifts = np.linspace(0.02, 0.2, 100)
    sd = np.sqrt(0.05 * 0.95)
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.plot(lifts * 100, [sample_size(sd, x * 0.05) for x in lifts], color=BLUE)
    for lift in (0.05, 0.10, 0.20):
        n = sample_size(sd, lift * 0.05)
        ax.plot(lift * 100, n, "o", color=BLUE, ms=8, mec="white", mew=2)
        label = f"{lift:.0%}: {n:,} người".replace(",", " ")
        right = lift == 0.20
        ax.annotate(
            label,
            (lift * 100, n),
            xytext=(0 if right else 8, -18 if right else 8),
            textcoords="offset points",
            ha="right" if right else "left",
        )
    ax.set_yscale("log")
    ax.set_ylim(3000, 1_000_000)
    ax.set_xlabel("Mức tăng tương đối cần phát hiện (%)")
    ax.set_title("Số người mỗi nhóm (thang log), tỉ lệ nền 5%, lực 80%")
    save(fig, "b2-co-mau")


def xem_nhieu_lan() -> None:
    looks = [1, 2, 3, 5, 7, 10, 14, 20, 30, 40, 50]
    rate = [100 * crossing_probability(np.full(k, 1.96))[-1] for k in looks]
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.plot(looks, rate, color=ORANGE, marker="o", ms=5)
    ax.axhline(5, color=MUTED, lw=1.2, ls="--")
    ax.text(50, 5.7, "mức 5% đã định", ha="right", color=MUTED)
    for k in (1, 5, 14, 30):
        y = rate[looks.index(k)]
        ax.annotate(f"{y:.0f}%", (k, y), xytext=(7, -11), textcoords="offset points")
    ax.set_ylim(0, 37)
    ax.set_xlabel("Số lần xem kết quả, cách đều nhau")
    ax.set_title("Tỉ lệ báo động giả (%) khi dừng ở lần đầu có p < 0.05")
    save(fig, "d1-xem-nhieu-lan")


def khoang_tin_cay() -> None:
    n = np.linspace(200, 20_000, 400)
    var = 2 / n
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.plot(
        n, always_valid_radius(var, 0.1), color=ORANGE, label="luôn hợp lệ, xem lúc nào cũng được"
    )
    ax.plot(n, 1.96 * np.sqrt(var), color=BLUE, label="thường, chỉ xem một lần")
    ax.set_ylim(0, 0.3)
    ax.legend()
    ax.set_xlabel("Số người mỗi nhóm")
    ax.set_title("Nửa độ rộng khoảng tin cậy 95% (đơn vị: độ lệch chuẩn của metric)")
    save(fig, "d2-khoang-tin-cay")


if __name__ == "__main__":
    co_mau()
    xem_nhieu_lan()
    khoang_tin_cay()
