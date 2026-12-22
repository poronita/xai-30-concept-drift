# When the rule changes but the inputs do not

**Question:** Can input monitoring see a change in the relationship?

## Result

![result](figure.png)

| month | accuracy | max_ks_on_inputs |
|---|---|---|
| 1 | 0.8313 | 0.0269 |
| 2 | 0.8473 | 0.0176 |
| 3 | 0.834 | 0.0273 |
| 4 | 0.8327 | 0.0249 |
| 5 | 0.842 | 0.0377 |
| 6 | 0.8067 | 0.0378 |
| 7 | 0.7507 | 0.0338 |
| 8 | 0.6927 | 0.0249 |
| 9 | 0.668 | 0.0511 |
| 10 | 0.55 | 0.0367 |
| 11 | 0.524 | 0.0336 |
| 12 | 0.5247 | 0.0431 |

Input distributions stay flat while the rule changes underneath, so input monitoring alone would miss it. See the accuracy line.

## Run it

```bash
pip install -r requirements.txt
python -m unittest -v
python experiment.py
```

`notebook.ipynb` is the same thing as a self-contained Kaggle notebook. No downloads needed.

## Keep in mind

A deliberately extreme simulation to make the blind spot visible.

This is a small teaching study. The numbers describe this setup only, and an explanation of a
model is not evidence that a feature causes anything.
