# Multilevel Markov Chain Monte Carlo for a Class of Partially Observed Diffusions with Noiseless Observations: Constructive Lean 4 Universal multilevel telescoping identity proving coarse base estimator plus fine-level increments reproduces finest-level expectation identically (`e0 + (e1 - e0) + (e2 - e1) + (e3 - e2) = e3`) on `Int`

- **Original Paper:** Riccardo Saporiti, Fabio Nobile, Ajay Jasra, [arXiv:2612.00241](https://arxiv.org/abs/2612.00241)
- **Date (UTC):** 2026-12-04T07:17:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`166bc6be8969fc0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mlmcmc_noiseless.py`](src/verify_mlmcmc_noiseless.py), [`lean/MlmcmcNoiseless.lean`](lean/MlmcmcNoiseless.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Riccardo Saporiti, Fabio Nobile, Ajay Jasra ([arXiv:2612.00241](https://arxiv.org/abs/2612.00241), *Multilevel Markov Chain Monte Carlo for a Class of Partially Observed Diffusions with Noiseless Observations*) study Multilevel Markov Chain Monte Carlo for a Class of Partially Observed Diffusions with Noiseless Observations.

## Our Verified Contribution

1. **Universal multilevel telescoping identity proving coarse base estimator plus fine-level increments reproduces finest-level expectation identically (`e0 + (e1 - e0) + (e2 - e1) + (e3 - e2) = e3`) on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multilevel-MCMC Four-Level Exact Telescoping Unbiasedness Identity) (Python `0/0/0`, `166bc6be8969fc0b`):** exact-Q/integer verification.
