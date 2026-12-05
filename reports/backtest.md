# Backtest

Walk-forward, out of sample, run `20261205T151547Z-weekly-f7a0e6` at 2026-12-05T15:15:47Z. Stocks: next-session direction (close up) of S&P 500 members; IPOs: a first close 20% or more above the offer. Base rate, random walk and average recent IPO are the baselines; DM is Diebold-Mariano (HLN-corrected), the bootstrap is a moving-block one.

## Stocks: next-day direction

1,157,637 out-of-sample predictions, 2017-01-03 to 2026-12-03.

| forecaster | Brier | log loss | hit rate | ECE | MAE | RMSE |
|---|---|---|---|---|---|---|
| model | 0.2498 | 0.6927 | 51.5% | 0.008 | 0.0142 | 0.0220 |
| base | 0.2499 | 0.6929 | 51.7% | 0.011 | 0.0140 | 0.0219 |
| rw | 0.2500 | 0.6931 | 50.0% | 0.018 | 0.0140 | 0.0219 |

| comparison | mean loss difference | DM p | DM p (Holm) | bootstrap 95% CI | bootstrap p |
|---|---|---|---|---|---|
| model vs base: brier | -0.00010 | 0.542 | 1 | [-0.00037, +0.00024] | 0.541 |
| model vs base: log_loss | -0.00020 | 0.526 | 1 | [-0.00075, +0.00048] | 0.521 |
| model vs base: abs_error | +0.00012 | 1.99e-06 | 1.19e-05 | [+0.00007, +0.00018] | 0.0005 |
| model vs rw: brier | -0.00025 | 0.347 | 1 | [-0.00072, +0.00029] | 0.324 |
| model vs rw: log_loss | -0.00049 | 0.348 | 1 | [-0.00144, +0.00059] | 0.324 |
| model vs rw: abs_error | +0.00012 | 1.99e-06 | 1.19e-05 | [+0.00007, +0.00018] | 0.0005 |

The model does not beat the best baseline (base) on Brier at the 5% level after Holm.
A negative difference means the model's loss is lower.

## IPOs: first-day pop

No resolved out-of-sample predictions yet.

## Leakage test (scrambled future)

- stocks: passed at cutoffs 2021-06-17, 2024-03-12, 2026-05-20 (largest change 0)
- IPOs: passed at cutoffs  (largest change 0)
