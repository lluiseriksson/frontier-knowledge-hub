# STORK: STeps Or Reduced-precision Kernels?: Constructive Lean 4 Universal compute-product monotonicity proving reducing optimization steps (`s1 <= s2`) and per-step kernel bit-cost (`c1 <= c2`) jointly reduces total compute (`s1 * c1 <= s2 * c2`)

- **Original Paper:** Arnab Sanyal, Sandeep P. Chinchali, [arXiv:2612.02199](https://arxiv.org/abs/2612.02199)
- **Date (UTC):** 2026-12-04T07:16:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`09fe585024b8c93f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stork_steps_rp.py`](src/verify_stork_steps_rp.py), [`lean/StorkStepsRp.lean`](lean/StorkStepsRp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arnab Sanyal, Sandeep P. Chinchali ([arXiv:2612.02199](https://arxiv.org/abs/2612.02199), *STORK: STeps Or Reduced-precision Kernels?*) study STORK: STeps Or Reduced-precision Kernels?.

## Our Verified Contribution

1. **Universal compute-product monotonicity proving reducing optimization steps (`s1 <= s2`) and per-step kernel bit-cost (`c1 <= c2`) jointly reduces total compute (`s1 * c1 <= s2 * c2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (STORK Step-Count and Reduced-Precision Kernel Cost Monotonicity) (Python `0/0/0`, `09fe585024b8c93f`):** exact-Q/integer verification.
