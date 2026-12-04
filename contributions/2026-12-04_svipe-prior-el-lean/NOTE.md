# SVIPE: Sequentially Verified Prior Elicitation for Guaranteed Knowledge-Driven Bayesian Inference: Constructive Lean 4 Universal Conjugate-Posterior Evidence Conservation proving elicited prior pseudocounts `(a0, b0)` updated by `(s, f)` observations preserve exact total concentration `(a0 + s) + (b0 + f) = (a0 + b0) + (s + f)` and bound posterior numerator `a0 + s <= (a0 + s) + (b0 + f)`

- **Original Paper:** Giulia Foroni, Olivier Humbert, Marco Lorenzi, [arXiv:2612.05696](https://arxiv.org/abs/2612.05696)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4255da972edf9edf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_svipe_prior_el.py`](src/verify_svipe_prior_el.py), [`lean/SvipePriorEl.lean`](lean/SvipePriorEl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giulia Foroni, Olivier Humbert, Marco Lorenzi ([arXiv:2612.05696](https://arxiv.org/abs/2612.05696), *SVIPE: Sequentially Verified Prior Elicitation for Guaranteed Knowledge-Driven Bayesian Inference*) study SVIPE: Sequentially Verified Prior Elicitation for Guaranteed Knowledge-Driven Bayesian Inference.

## Our Verified Contribution

1. **Universal Conjugate-Posterior Evidence Conservation proving elicited prior pseudocounts `(a0, b0)` updated by `(s, f)` observations preserve exact total concentration `(a0 + s) + (b0 + f) = (a0 + b0) + (s + f)` and bound posterior numerator `a0 + s <= (a0 + s) + (b0 + f)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SVIPE Verified Conjugate Beta-Binomial Pseudocount Conservation) (Python `0/0/0`, `4255da972edf9edf`):** exact-Q/integer verification.
