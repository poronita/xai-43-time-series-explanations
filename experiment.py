"""Lag features, a time-ordered split, and permutation importance."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance

SEED = 181
LAGS = 10


def series(n=1500, seed=SEED):
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    noise = np.zeros(n)
    for i in range(1, n):
        noise[i] = 0.6 * noise[i - 1] + rng.normal(0, 0.5)
    return 10 + 3 * np.sin(2 * np.pi * t / 7) + noise


def lagged(y, lags=LAGS):
    X = np.column_stack([y[lags - k:len(y) - k] for k in range(1, lags + 1)])
    return X, y[lags:]


def run():
    X, y = lagged(series())
    cut = int(0.75 * len(y))  # never shuffle a time series
    model = RandomForestRegressor(150, min_samples_leaf=3, random_state=SEED).fit(X[:cut], y[:cut])
    imp = permutation_importance(model, X[cut:], y[cut:], n_repeats=10, random_state=SEED).importances_mean
    table = pd.DataFrame({"lag_days": range(1, LAGS + 1), "importance": imp})
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(table.lag_days, table.importance, color="#1f5fa8")
    ax.set_xlabel("lag (days)")
    return table, fig


if __name__ == "__main__":
    from report import save

    save(*run())
