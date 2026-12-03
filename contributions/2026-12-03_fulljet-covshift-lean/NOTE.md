# Sampling complexity of full-jet recovery for unknown finite-index maps under Gaussian covariate shift: Constructive Lean 4 Universal Covariate-Shift Phase-Transition Equivalence at tau* = r/(2s)

- **Original Paper:** Sejun Oh, [arXiv:2612.00869](https://arxiv.org/abs/2612.00869)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bac867f3327c7367`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fulljet_covshift.py`](src/verify_fulljet_covshift.py), [`lean/FulljetCovshift.lean`](lean/FulljetCovshift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sejun Oh ([arXiv:2612.00869](https://arxiv.org/abs/2612.00869), *Sampling complexity of full-jet recovery for unknown finite-index maps under Gaussian covariate shift*) prove sharp minimax risk exponent min(2s/r, 1/tau*) and sample complexity exponent max(r/s, 2*tau*) with phase transition at tau* = r/(2s).

## Our Verified Contribution

1. **Universal Covariate-Shift Phase-Transition Equivalence at tau* = r/(2s) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Risk-vs-Sample Exponent Product-2 Duality Audit (Python `0/0/0`, `bac867f3327c7367`):** exact-Q/integer verification.
