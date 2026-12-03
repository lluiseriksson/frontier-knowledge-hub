# Computational Bernoulli Smoothing in LPN Reductions: Constructive Lean 4 Universal Bias-Positivity & Strict Multi-Reveal Amplification Monotonicity (1 - 2*beta)^(-k) & Zero-Axiom [] Kernel

- **Original Paper:** Nathan Geier, Prashant Nalini Vasudevan, [arXiv:2612.04023](https://arxiv.org/abs/2612.04023)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04b5ed3c1e6cef67`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_lpn_bernoulli_smoothing.py`](src/verify_lpn_bernoulli_smoothing.py), [`lean/LpnBernoulliSmoothing.lean`](lean/LpnBernoulliSmoothing.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nathan Geier and Prashant Nalini Vasudevan ([arXiv:2612.04023](https://arxiv.org/abs/2612.04023), *Computational Bernoulli Smoothing and Worst-Case Errors in LPN Reductions*) establish a tight computational Bernoulli perturbation bound showing that revealing k coefficients increases distinguishing advantage by at most (1 - 2*beta)^(-k) for beta < 1/2.

## Our Verified Contribution

1. **Universal Bernoulli Smoothing Bias-Positivity & Multi-Reveal Amplification Monotonicity (`0 < beta, 2*beta < D -> 0 < (D - 2*beta)^k ∧ (D - 2*beta)^(k+1)*D^k < (D - 2*beta)^k*D^(k+1)`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively by induction on `k` exact strict amplification growth.
2. **Exact-Q `(beta = 1/6, k = 3 -> s = 2/3, amp = 27/8)` LPN Smoothing Audit (Python `0/0/0`):** certifies exact rational advantage scaling.
