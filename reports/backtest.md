# Backtest

Walk-forward, out of sample, run `20261219T113228Z-weekly-24f095` at 2026-12-19T11:32:28Z. Stocks: next-session direction (close up) of S&P 500 members; IPOs: a first close 20% or more above the offer. Base rate, random walk and average recent IPO are the baselines; DM is Diebold-Mariano (HLN-corrected), the bootstrap is a moving-block one.

## Stocks: next-day direction

1,162,160 out-of-sample predictions, 2017-01-03 to 2026-12-16.

| forecaster | Brier | log loss | hit rate | ECE | MAE | RMSE |
|---|---|---|---|---|---|---|
| model | 0.2498 | 0.6927 | 51.4% | 0.008 | 0.0142 | 0.0220 |
| base | 0.2499 | 0.6929 | 51.7% | 0.011 | 0.0141 | 0.0219 |
| rw | 0.2500 | 0.6931 | 50.0% | 0.018 | 0.0141 | 0.0219 |

| comparison | mean loss difference | DM p | DM p (Holm) | bootstrap 95% CI | bootstrap p |
|---|---|---|---|---|---|
| model vs base: brier | -0.00009 | 0.553 | 1 | [-0.00037, +0.00023] | 0.555 |
| model vs base: log_loss | -0.00020 | 0.536 | 1 | [-0.00077, +0.00045] | 0.538 |
| model vs base: abs_error | +0.00012 | 1.57e-06 | 9.43e-06 | [+0.00007, +0.00017] | 0.0005 |
| model vs rw: brier | -0.00023 | 0.386 | 1 | [-0.00070, +0.00029] | 0.377 |
| model vs rw: log_loss | -0.00045 | 0.387 | 1 | [-0.00140, +0.00060] | 0.378 |
| model vs rw: abs_error | +0.00012 | 1.57e-06 | 9.43e-06 | [+0.00007, +0.00017] | 0.0005 |

The model does not beat the best baseline (base) on Brier at the 5% level after Holm.
A negative difference means the model's loss is lower.

## IPOs: first-day pop

No resolved out-of-sample predictions yet.

## Leakage test (scrambled future)

- stocks: passed at cutoffs 2021-06-24, 2024-03-22, 2026-06-04 (largest change 0)
- IPOs: passed at cutoffs  (largest change 0)
