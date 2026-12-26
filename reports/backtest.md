# Backtest

Walk-forward, out of sample, run `20261226T123105Z-weekly-6a4564` at 2026-12-26T12:31:05Z. Stocks: next-session direction (close up) of S&P 500 members; IPOs: a first close 20% or more above the offer. Base rate, random walk and average recent IPO are the baselines; DM is Diebold-Mariano (HLN-corrected), the bootstrap is a moving-block one.

## Stocks: next-day direction

1,164,675 out-of-sample predictions, 2017-01-03 to 2026-12-23.

| forecaster | Brier | log loss | hit rate | ECE | MAE | RMSE |
|---|---|---|---|---|---|---|
| model | 0.2498 | 0.6927 | 51.4% | 0.008 | 0.0142 | 0.0220 |
| base | 0.2499 | 0.6929 | 51.7% | 0.011 | 0.0141 | 0.0219 |
| rw | 0.2500 | 0.6931 | 50.0% | 0.018 | 0.0141 | 0.0219 |

| comparison | mean loss difference | DM p | DM p (Holm) | bootstrap 95% CI | bootstrap p |
|---|---|---|---|---|---|
| model vs base: brier | -0.00008 | 0.601 | 1 | [-0.00039, +0.00022] | 0.595 |
| model vs base: log_loss | -0.00017 | 0.583 | 1 | [-0.00079, +0.00043] | 0.575 |
| model vs base: abs_error | +0.00012 | 1.48e-06 | 8.87e-06 | [+0.00007, +0.00017] | 0.0005 |
| model vs rw: brier | -0.00023 | 0.371 | 1 | [-0.00071, +0.00028] | 0.361 |
| model vs rw: log_loss | -0.00047 | 0.372 | 1 | [-0.00142, +0.00057] | 0.361 |
| model vs rw: abs_error | +0.00012 | 1.48e-06 | 8.87e-06 | [+0.00007, +0.00017] | 0.0005 |

The model does not beat the best baseline (base) on Brier at the 5% level after Holm.
A negative difference means the model's loss is lower.

## IPOs: first-day pop

No resolved out-of-sample predictions yet.

## Leakage test (scrambled future)

- stocks: passed at cutoffs 2021-06-28, 2024-03-27, 2026-06-09 (largest change 0)
- IPOs: passed at cutoffs  (largest change 0)
