# Sweep #570 — Elephant Random Walks & Fractional Brownian Motions: Constructive Lean 4 Critical p=3/4 Exact Harmonic Variance E[S_n^2] = n H_n, Martingale Cancellation & Regime Trichotomy (`arXiv:2612.01525`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Yuzaburo Nakano ([arXiv:2612.01525](https://arxiv.org/abs/2612.01525))
- **Contribution:** `contributions/2026-12-03_elephant-random-walk-critical-harmonic-variance-and-martingale-lean` (#554)
- **Verification:** Python `0/0/0` (`1e825ed6b5d73449`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **ERW Critical Harmonic Variance `E[S_n^2] = n H_n` & Martingale Recursion (Lean 4 `4/4`, `0 Classical.choice`):** proves `p_c=3/4` regime trichotomy, arbitrary-`n` martingale cancellation, exact critical `v_n = n H_n`, and ballistic `v_n = n^2`.
  - **435-Check Exact Rational ERW Audit (`0/0/0`):** verifies `n=1..100` critical `n H_n`, 216 martingale steps, and 119 regime trichotomies.
