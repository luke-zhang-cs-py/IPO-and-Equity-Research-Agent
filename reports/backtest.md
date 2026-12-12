# Backtest

Walk-forward, out of sample, run `20261212T213857Z-weekly-897b17` at 2026-12-12T21:38:57Z. Stocks: next-session direction (close up) of S&P 500 members; IPOs: a first close 20% or more above the offer. Base rate, random walk and average recent IPO are the baselines; DM is Diebold-Mariano (HLN-corrected), the bootstrap is a moving-block one.

## Stocks: next-day direction

1,160,148 out-of-sample predictions, 2017-01-03 to 2026-12-10.

| forecaster | Brier | log loss | hit rate | ECE | MAE | RMSE |
|---|---|---|---|---|---|---|
| model | 0.2498 | 0.6927 | 51.4% | 0.008 | 0.0142 | 0.0220 |
| base | 0.2499 | 0.6929 | 51.7% | 0.011 | 0.0141 | 0.0219 |
| rw | 0.2500 | 0.6931 | 50.0% | 0.018 | 0.0141 | 0.0219 |

| comparison | mean loss difference | DM p | DM p (Holm) | bootstrap 95% CI | bootstrap p |
|---|---|---|---|---|---|
| model vs base: brier | -0.00010 | 0.543 | 1 | [-0.00039, +0.00024] | 0.541 |
| model vs base: log_loss | -0.00020 | 0.526 | 1 | [-0.00078, +0.00048] | 0.522 |
| model vs base: abs_error | +0.00012 | 1.66e-06 | 9.97e-06 | [+0.00007, +0.00018] | 0.0005 |
| model vs rw: brier | -0.00023 | 0.374 | 1 | [-0.00072, +0.00030] | 0.369 |
| model vs rw: log_loss | -0.00046 | 0.375 | 1 | [-0.00144, +0.00060] | 0.369 |
| model vs rw: abs_error | +0.00012 | 1.66e-06 | 9.97e-06 | [+0.00007, +0.00018] | 0.0005 |

The model does not beat the best baseline (base) on Brier at the 5% level after Holm.
A negative difference means the model's loss is lower.

## IPOs: first-day pop

No resolved out-of-sample predictions yet.

## Leakage test (scrambled future)

- stocks: passed at cutoffs 2021-06-22, 2024-03-18, 2026-05-28 (largest change 0)
- IPOs: passed at cutoffs  (largest change 0)
