"""Sweep physical error rate and code distance; write a CSV and a threshold plot.

Usage:
    python run_threshold.py                # full run (about 1 to 3 minutes on a laptop)
    python run_threshold.py --shots 2000   # quick check
"""

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.qec import logical_error_rate

DISTANCES = [3, 5, 7]
PHYSICAL_RATES = [0.002, 0.003, 0.004, 0.005, 0.006, 0.008, 0.010]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shots", type=int, default=20000)
    parser.add_argument("--out", type=Path, default=Path("results"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    rows = []
    for d in DISTANCES:
        for p in PHYSICAL_RATES:
            rate = logical_error_rate(d, p, args.shots, seed=d * 1000 + int(p * 1e5))
            rows.append({"distance": d, "p_physical": p, "p_logical": rate, "shots": args.shots})
            print(f"d={d} p={p:.4f} logical={rate:.5f}")

    csv_path = args.out / "threshold.csv"
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    fig, ax = plt.subplots(figsize=(6, 4.5))
    for d in DISTANCES:
        sub = [r for r in rows if r["distance"] == d]
        ax.loglog([r["p_physical"] for r in sub], [max(r["p_logical"], 1e-6) for r in sub],
                  marker="o", label=f"d = {d}")
    ax.set_xlabel("physical error rate p")
    ax.set_ylabel("logical error rate (memory experiment of d rounds)")
    ax.set_title("Surface code memory, matching decoder")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(args.out / "threshold.png", dpi=150)
    print(f"Wrote {csv_path} and threshold.png")


if __name__ == "__main__":
    main()
