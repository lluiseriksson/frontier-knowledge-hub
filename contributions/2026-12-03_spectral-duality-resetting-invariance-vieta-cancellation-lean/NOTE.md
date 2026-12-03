# Spectral Duality Structures & Resetting-Rate-Independent Exit Probability: Constructive Lean 4 Exact L=1/L=2 Resetting Elimination, Vieta Cancellation & 48-System Rational Audit

- **Original Paper:** Juan Antonio Vega Coso, [arXiv:2612.04119](https://arxiv.org/abs/2612.04119)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28b01fd17930a6a7`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_spectral_duality_resetting_invariance.py`](src/verify_spectral_duality_resetting_invariance.py), [`lean/SpectralDualityResettingInvariance.lean`](lean/SpectralDualityResettingInvariance.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juan Antonio Vega Coso ([arXiv:2612.04119](https://arxiv.org/abs/2612.04119), *Spectral duality structures: skeletons, axioms and the category of skeletons*) develops the algebraic skeleton framework explaining why a biased random walk on a symmetric interval with geometric resetting exits through `+L` from the midpoint with probability `1 / (1 + sqrt(K))`, completely independent of the resetting rate `r`.

## Our Verified Contribution

1. **Universal `L = 1` & `L = 2` Cleared-Integer Resetting-Factor Cancellation & Vieta Root-Product Invariance (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively with zero division: (a) universal `L = 1` midpoint resetting cancellation `(p + q)*h0 = p*U` independent of `r`; (b) universal `L = 2` 3-state harmonic resetting elimination proving `(p^2 + q^2)*h0 = p^2*U` for EVERY resetting rate `r` (`R - r != 0`); and (c) universal Vieta root-product cancellation `(s*q)*p = (s*p)*q` (showing `lam_+ * lam_- = q/p` is independent of `s = 1 - r`!) plus exact `L = 2` (`9/13`) and `L = 3` (`27/28`) evaluations.
2. **48-System Exact Rational Gaussian-Elimination Resetting-Invariance & Off-Midpoint Contrast Audit (Python `0/0/0`):** Solves 48 exact rational `(L, p, r)` resetting boundary-value systems (`L = 1..4`, `4` drifts, `4` resetting rates), verifying `h(0) == p^L / (p^L + q^L)` identically while off-midpoint `h(1)` varies strictly with `r`.
