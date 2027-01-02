# Backtest

Walk-forward, out of sample, run `20270102T130556Z-weekly-3fcf8c` at 2027-01-02T13:05:56Z. Stocks: next-session direction (close up) of S&P 500 members; IPOs: a first close 20% or more above the offer. Base rate, random walk and average recent IPO are the baselines; DM is Diebold-Mariano (HLN-corrected), the bootstrap is a moving-block one.

## Stocks: next-day direction

1,166,687 out-of-sample predictions, 2017-01-03 to 2026-12-30.

| forecaster | Brier | log loss | hit rate | ECE | MAE | RMSE |
|---|---|---|---|---|---|---|
| model | 0.2498 | 0.6927 | 51.4% | 0.008 | 0.0142 | 0.0220 |
| base | 0.2499 | 0.6929 | 51.7% | 0.011 | 0.0140 | 0.0219 |
| rw | 0.2500 | 0.6931 | 50.0% | 0.018 | 0.0140 | 0.0219 |

| comparison | mean loss difference | DM p | DM p (Holm) | bootstrap 95% CI | bootstrap p |
|---|---|---|---|---|---|
| model vs base: brier | -0.00010 | 0.534 | 1 | [-0.00038, +0.00020] | 0.528 |
| model vs base: log_loss | -0.00020 | 0.518 | 1 | [-0.00078, +0.00040] | 0.505 |
| model vs base: abs_error | +0.00012 | 1.53e-06 | 9.21e-06 | [+0.00007, +0.00017] | 0.0005 |
| model vs rw: brier | -0.00023 | 0.366 | 1 | [-0.00071, +0.00028] | 0.353 |
| model vs rw: log_loss | -0.00047 | 0.367 | 1 | [-0.00143, +0.00057] | 0.355 |
| model vs rw: abs_error | +0.00012 | 1.53e-06 | 9.21e-06 | [+0.00007, +0.00017] | 0.0005 |

The model does not beat the best baseline (base) on Brier at the 5% level after Holm.
A negative difference means the model's loss is lower.

## IPOs: first-day pop

No resolved out-of-sample predictions yet.

## Leakage test (scrambled future)

- stocks: passed at cutoffs 2021-06-30, 2024-04-02, 2026-06-15 (largest change 0)
- IPOs: passed at cutoffs  (largest change 0)
