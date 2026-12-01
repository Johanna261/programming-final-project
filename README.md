# Programming I – Final Project

## Team

| Full name | GitHub username |
|---|---|
| Johanna Bohling | Johanna261 |
| Ksenia Vibe | kseniavibe12 |
| Aitor Sanchez | aiitor05 | 
| Eric Torne | ericote2005-lgtm | 

## Setup & Run

```bash
conda env create -f environment.yml
conda activate airbnb-sim
pip install -e .
python main.py   # creates reports/graph1.png and reports/graph2_v0.png
```

## Part 2 – Datasets (Inside Airbnb)

Please download the following files and save them in `data/` with exactly these names:

| File in `data/` | Download link |
|---|---|
| `barcelona_2026-09-17_listings.csv.gz` | https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/data/listings.csv.gz |
| `madrid_2026-09-17_listings.csv.gz` | https://data.insideairbnb.com/spain/comunidad-de-madrid/madrid/2026-09-17/data/listings.csv.gz |

Then run `notebooks/part2.ipynb` → creates `reports/graph3.png`.

## Notes

- Random seed: 42 (set in `main.py`)
- Grid convention: `place_id = y * size + x`, with `y = 0` being the bottom row


## Rule change (v1): local preference

**Original rule** (`approve_bids` in `city.py`): bids are ranked only by their spread
(the buyer's money minus the asking price). The richest neighbour always wins, no matter
where they come from.

**Why we changed it.** Real sellers are more complex than that: who you sell to matters.
People often dislike outsiders buying homes in their neighbourhood to make a profit, pushing
prices up and displacing the people they know. We wanted the model to reflect this local
preference, so that neighbours get a better chance of buying a property even when they have
less money than an outsider.

**New rule** (`approve_bids_v1` in `city.py`): when a bid comes from a local buyer, its
priority is increased by 10% of the bid price for each of two conditions:
- **Neighbour**: the buyer comes from the area where the property is.
- **Acquaintance**: the buyer comes from the same area as the seller.

A buyer who meets both gets +20%; an outsider gets nothing. The bonus only changes the order
in which bids are evaluated: the buyer still pays the original bid price. The original
`approve_bids` is kept unchanged for comparison, and `clear_market` uses one or the other
depending on the switch `USE_V1` in `main.py`.

**How to run it.** Set `USE_V1 = True` in `main.py` and run `python main.py`: this creates
`reports/graph1_v1.png` and `reports/graph2_v1.png`. With `USE_V1 = False` (default),
`main.py` creates `graph1.png` and `graph2_v0.png` with the original rule.

**Expected effect.** Fewer properties bought by outsiders, and ownership and wealth spread
more evenly across areas.

**What actually happened.** The effect on ownership was small: 53 of 100 hosts end up with
no property in both versions, and the largest host owns 3 places with the original rule and
4 with the new one. Hosts mostly bid on neighbouring places of their own area, so local buyers
already won most auctions; the bonus only matters at the borders between areas. The effect
on wealth was clearer (compare `graph1.png` and `graph1_v1.png`): the richest host goes from
about 34 to about 30 million, the top half of hosts is more equal, and more hosts from the
cheaper areas (0 and 1) are among the richest.

**A side observation.** Wealth reaches tens of millions because buyers bid all their money:
the payment goes to the seller and, at the same time, becomes the new price of the property,
so every sale raises total recorded wealth. A natural next rule change would be to bid only
the asking price plus a margin.