# FIFA World Cup 2026 — Player Evaluation & Match Prediction

Predicts win/draw/loss probabilities for upcoming FIFA World Cup 2026 matches,
using team strength (Elo + squad ratings) and updates live as results come in.

## Project structure

```
fifa-worldcup-ml/
├── data/
│   ├── raw/            # untouched downloaded datasets (never edit by hand)
│   └── processed/       # cleaned/merged data ready for modeling
├── notebooks/            # exploration & sprint notebooks (Kaggle/Colab exports go here)
├── models/               # saved trained models (.pkl / .json)
├── app/                  # Streamlit dashboard (Sprint 6)
├── src/                  # reusable Python modules (cleaning, features, elo, sim)
├── requirements.txt
└── README.md
```

## Sprint status

- [x] Sprint 0 — Environment & repo skeleton
- [ ] Sprint 1 — Data cleaning + Elo baseline (Kaggle Notebook)
- [ ] Sprint 2 — Player evaluation model (Kaggle Notebook)
- [ ] Sprint 3 — Merge + match model (Google Colab)
- [ ] Sprint 4 — Monte Carlo tournament simulation (Google Colab)
- [ ] Sprint 5 — Backtest & validation (Google Colab)
- [ ] Sprint 6 — Dashboard app (Local, this repo)
- [ ] Sprint 7 — Live iteration (ongoing through July 19, 2026)

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Data sources

See `data/raw/SOURCES.md` for the exact datasets to download and where to put them.

## Workflow

1. Do exploratory/model-training work in Kaggle Notebooks or Google Colab (see SOURCES.md for why).
2. Export finished `.ipynb` files into `notebooks/` and commit them here for version history.
3. Export cleaned data into `data/processed/` and trained models into `models/`.
4. Build/update the Streamlit app in `app/` to consume `models/` + `data/processed/`.
