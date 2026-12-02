import random
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from final_project import City
from matplotlib.ticker import MaxNLocator

SEED = 42
SIZE = 10
STEPS = 180  # 15 years
AREA_RATES = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}
USE_V1 = False #switch: False = original rule (graph1 + graph2_v0), True = rule change (graph1_v1 + graph2_v1)
REPORTS = Path(__file__).resolve().parent / "reports"


def main():
    random.seed(SEED)
    REPORTS.mkdir(exist_ok=True)

    city = City(SIZE, AREA_RATES)
    city.use_v1 = USE_V1
    city.initialize()
    for _ in range(STEPS):
        city.iterate()
    # graph1 (with original and changed rule)
    if USE_V1:
        graph1_name = "graph1_v1.png"
        graph2_name = "graph2_v1.png"
        model_label = "Rule Change: Local Preference"

    else:
        graph1_name = "graph1.png" #Not adding "_v0" because brief requires this name
        graph2_name = "graph2_v0.png"
        model_label = "Baseline model"

    # graph1: wealth of each host (graph1.png or graph1_v1.png, depending on USE_V1)
    # Wealth of each host: profits + most recent sale price of every property owned
    rows = []
    for host in city.hosts:
        property_value = 0
        for pid in host.assets:
            place = city.places[pid]
            property_value += place.price[max(place.price)]
        rows.append({"host_id": host.host_id, "area": host.area, "wealth": host.profits + property_value})

    df = pd.DataFrame(rows)
    df = df.sort_values("wealth")

    # One colour per area of origin
    area_colors = {0: "tab:blue", 1: "tab:orange", 2: "tab:green", 3: "tab:red"}
    df["color"] = df["area"].map(area_colors)

    # One bar per host, sorted from the smallest to the largest wealth
    plt.figure(figsize=(12, 5))
    plt.bar(range(1, len(df) + 1), df["wealth"] / 1e6, color=df["color"])
    plt.xlabel("Hosts (sorted by wealth)")
    plt.ylabel("Wealth (million €)")
    plt.title(f"Wealth of each host after 15 years ({model_label})")
    legend = [Patch(color=c, label=f"Area {a}") for a, c in area_colors.items()]
    plt.legend(handles=legend, title="Area of origin")
    plt.savefig(REPORTS / graph1_name, dpi=300)
    plt.close()
    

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
    ax1.yaxis.set_major_locator(MaxNLocator(integer=True))
    n_empty = sum(1 for c in counts if c == 0)
    ax1.set_title(f"{model_label}: after 15 years, {n_empty} of {len(counts)} hosts own no property",
                  fontsize=13, fontweight="bold")
    ax1.grid(True, alpha=0.3)

    # Bottom panel: Monthly sales over 180 months (transaction freeze)
    ax2.bar(steps_list, monthly_tx, color="#2ca02c", alpha=0.75, width=0.8)
    ax2.set_xlabel("Month (Step)")
    ax2.set_ylabel("Approved Transactions")
    ax2.set_title("Monthly Property Sales Over 180 Months", fontsize=11)
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(REPORTS / graph2_name, dpi=300)
    plt.close()

if __name__ == "__main__":
    main()
