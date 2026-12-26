# Oil Price Forecasting App

Forecasts the crude oil price 4 weeks ahead and turns it into a simple buy, wait or neutral signal for companies that purchase diesel.

![Dashboard](docs/dashboard.png)

## Problem

A transport company buys fuel every week. Knowing whether prices are likely to rise or fall over the next month helps decide when to stock up. This project uses the crude oil price as a proxy for diesel.

## Features

- 4-week forecast with an error band (±1.96 × RMSE)
- Comparison of four regression models
- Interactive price history, savings calculator in Moroccan dirhams, and a rule-based purchase assistant (keyword rules, no LLM)
- Weekly data refresh and retraining, every Monday at 08:00 while the API is running

## Architecture

```mermaid
flowchart LR
    A[Yahoo Finance] --> B[auto_update.py]
    B --> C[preprocessing.py<br/>13 features]
    C --> D[train_models.py<br/>4 models]
    D --> E[Best model + scaler]
    E --> F[FastAPI]
    F --> G[React dashboard]
    H[APScheduler<br/>weekly] --> B
```

## Tech stack

- **ML:** scikit-learn, XGBoost, pandas
- **API:** FastAPI, APScheduler, yfinance
- **Frontend:** React 19, TypeScript, Vite, Recharts

## Getting started

Tested with Python 3.13 and Node.js 22.

```bash
git clone https://github.com/Nourrafaki/agent-ia-prediction-gasoil.git
cd agent-ia-prediction-gasoil
pip install -r requirements.txt
python src/train_models.py          # creates models/, not stored in Git
python -m uvicorn api.main:app --port 8000
```

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. The API documentation is at http://localhost:8000/docs. On Windows, once the dependencies are installed and the model is trained, `start.bat` launches both servers.

To refresh the data, run `python src/auto_update.py`. Avoid `src/collect_data.py`: if its source is unavailable, it replaces the dataset with simulated prices.

## Results

589 weekly prices, January 2015 to April 2026. Chronological 80/20 split: 448 training weeks, 112 test weeks.

| Model | RMSE ($) | MAE ($) | R² |
|---|---|---|---|
| **Linear regression** | **6.74** | **4.48** | **0.489** |
| Naive baseline (price stays the same) | 6.76 | 4.51 | 0.486 |
| Gradient boosting | 8.74 | 6.48 | 0.140 |
| XGBoost | 8.82 | 6.47 | 0.124 |
| Random forest | 9.58 | 7.31 | -0.035 |

**Reading the results:** the best model is only marginally better than assuming the price will not move. The forecast is a demonstration of an end-to-end ML system, not a basis for real purchasing decisions. Reproduce the baseline with `python src/baseline.py`.

## Technical choices

- **Chronological split, not random:** a random split would leak future prices into training.
- **Scaler fitted on the training set only**, for the same reason.

## Limitations and next steps

- The committed series matches WTI prices, although the code and interface label it Brent. The update script falls back to WTI when Brent is unavailable. Next step: reload Brent and record the source.
- The best model is selected on the test set. Next step: walk-forward validation with a separate final test period.
- Add external signals such as inventories, exchange rates and local diesel prices.

## Author

Nour Charif Rafaki, fourth-year academic project (PFA) at EMSI Casablanca, 2025-2026. Supervisor: Mouad Banane.
