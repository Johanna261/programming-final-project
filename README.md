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
