"""Same inputs, new rule: watch accuracy, not only feature distributions."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp
from sklearn.linear_model import LogisticRegression

SEED = 109


def month(rng, m, n=1500):
    X = rng.normal(size=(n, 3))
    swing = min(max(m - 5, 0) / 6, 1.0)  # the rule starts rotating after month 5
    w = np.array([1.5 * (1 - swing), 1.5 * swing, 0.5])
    y = (X @ w + rng.logistic(0, 0.5, n) > 0).astype(int)
    return X, y


def run():
    rng = np.random.default_rng(SEED)
    X0, y0 = month(rng, 0, 5000)
    model = LogisticRegression().fit(X0, y0)
    rows = []
    for m in range(1, 13):
        X, y = month(rng, m)
        rows.append({"month": m, "accuracy": model.score(X, y),
                     "max_ks_on_inputs": max(ks_2samp(X0[:, j], X[:, j]).statistic for j in range(3))})
    table = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(table.month, table.accuracy, "o-", label="accuracy")
    ax.plot(table.month, table.max_ks_on_inputs, "s-", label="largest input shift (KS)")
    ax.legend()
    ax.set_xlabel("month")
    return table, fig


if __name__ == "__main__":
    from report import save

    save(*run())
