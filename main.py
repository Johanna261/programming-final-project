import random
from pathlib import Path

import matplotlib.pyplot as plt

from final_project import City

SEED = 42
SIZE = 10
STEPS = 180  # 15 Jahre
AREA_RATES = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}

REPORTS = Path(__file__).resolve().parent / "reports"


def main():
    random.seed(SEED)
    REPORTS.mkdir(exist_ok=True)

    city = City(SIZE, AREA_RATES)
    city.initialize()
    for _ in range(STEPS):
        city.iterate()

    # TODO (Member 4): Wealth berechnen, graph1.png speichern
    # TODO (Member 3): graph2_v0.png speichern


if __name__ == "__main__":
    main()
