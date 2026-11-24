import random
from pathlib import Path

import matplotlib.pyplot as plt

from final_project import City

SEED = 42
SIZE = 10
STEPS = 180  # 15 years
AREA_RATES = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}

REPORTS = Path(__file__).resolve().parent / "reports"


def main():
    random.seed(SEED)
    REPORTS.mkdir(exist_ok=True)

    city = City(SIZE, AREA_RATES)
    city.initialize()
    for _ in range(STEPS):
        city.iterate()

    # TODO (Member 4): compute wealth, save graph1.png
    # TODO (Member 3): save graph2_v0.png
    steps_list = list(range(1, STEPS + 1))
    monthly_tx = [
        sum(1 for p in city.places if step in p.price)
        for step in steps_list
    ]
    counts = sorted([len(h.assets) for h in city.hosts], reverse=True)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7))

    # Top panel: Final property concentration (monopoly effect)
    ax1.bar(range(1, len(counts) + 1), counts, color="#1f77b4", width=0.8)
    ax1.set_xlabel("Host Rank (sorted by properties owned)")
    ax1.set_ylabel("Properties Owned")
    ax1.set_title("Final Property Concentration After 15 Years (Baseline Model)", fontsize=13, fontweight="bold")
    ax1.grid(True, alpha=0.3)

    # Bottom panel: Monthly sales over 180 months (transaction freeze)
    ax2.bar(steps_list, monthly_tx, color="#2ca02c", alpha=0.75, width=0.8)
    ax2.set_xlabel("Month (Step)")
    ax2.set_ylabel("Approved Transactions")
    ax2.set_title("Monthly Property Sales Over 180 Months", fontsize=11)
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(REPORTS / "graph2_v0.png", dpi=300)
    plt.close()

if __name__ == "__main__":
    main()
