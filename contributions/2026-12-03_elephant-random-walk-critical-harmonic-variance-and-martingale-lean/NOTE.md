# Elephant Random Walks & Fractional Brownian Motions: Constructive Lean 4 Critical p=3/4 Exact Harmonic Variance E[S_n^2] = n H_n, Martingale Cancellation & Regime Trichotomy

- **Original Paper:** Yuzaburo Nakano, [arXiv:2612.01525](https://arxiv.org/abs/2612.01525)
- **Date (UTC):** 2026-12-03T02:44:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e825ed6b5d73449`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_elephant_rw_moments.py`](src/verify_elephant_rw_moments.py), [`lean/ElephantRWMoments.lean`](lean/ElephantRWMoments.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuzaburo Nakano ([arXiv:2612.01525](https://arxiv.org/abs/2612.01525), *Elephant random walks and fractional Brownian motions*) characterizes Gaussian Volterra scaling limits of nearest-neighbor elephant random walks (ERWs), recovering fractional Brownian motion with Hurst parameter `H > 1/2` in the superdiffusive regime `p > 3/4`.

## Our Verified Contribution

1. **Exact ERW Regime Trichotomy, Martingale Cancellation & Critical `p = 3/4` Exact Harmonic Variance `E[S_n^2] = n H_n` (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively: (a) exact trichotomy comparing `α = 2p - 1` vs `1/2` (`H > 1/2` fBm threshold) equivalently as `4a` vs `3b` (`p_c = 3/4`); (b) exact cleared-denominator martingale scaling cancellation for `S_n / γ_n` at every step `n : Nat`; (c) exact closed-form critical variance identity proving `v_n = n * H_n` satisfies `v_{n+1} = ((n+1)/n) v_n + 1` for EVERY `n : Nat`; and (d) exact ballistic `p = 1` variance closed form `v_n = n^2` (`n(n+1)^2 = (n+2)n^2 + n`).
2. **435-Check Exact Rational ERW Variance & Martingale Audit (Python `0/0/0`):** Audits 100 steps of the critical `p=3/4` exact identity `v_n = n H_n`, 216 martingale factor steps, and 119 regime-trichotomy pairs.
