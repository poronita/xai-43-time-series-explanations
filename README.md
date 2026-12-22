# Explaining a forecast

**Question:** Which lags does a simple forecaster rely on?

## Result

![result](figure.png)

| lag_days | importance |
|---|---|
| 1 | 0.1819 |
| 2 | 0.001 |
| 3 | 0.0211 |
| 4 | 0.008 |
| 5 | 0.0062 |
| 6 | 0.0156 |
| 7 | 0.8474 |
| 8 | 0.0016 |
| 9 | 0.0115 |
| 10 | 0.0184 |

Lag 7 dominates (0.85), then lag 1. The forecaster found the weekly cycle.

## Run it

```bash
pip install -r requirements.txt
python -m unittest -v
python experiment.py
```

`notebook.ipynb` is the same thing as a self-contained Kaggle notebook. No downloads needed.

## Keep in mind

A synthetic series with a weekly cycle. Lags are correlated, so credit is shared.

This is a small teaching study. The numbers describe this setup only, and an explanation of a
model is not evidence that a feature causes anything.
