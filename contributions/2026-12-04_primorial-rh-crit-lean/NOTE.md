# A Restricted Primorial Criterion Equivalent to the Riemann Hypothesis: Constructive Lean 4 Universal Primorial Step Strictness proving multiplying any positive primorial `1 <= P` by a prime `2 <= p` strictly enlarges `P < p * P` with exact increment `p * P - P = (p - 1) * P`

- **Original Paper:** Abdelhai Doukali, [arXiv:2612.05104](https://arxiv.org/abs/2612.05104)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b7a0719403d330b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_primorial_rh_crit.py`](src/verify_primorial_rh_crit.py), [`lean/PrimorialRhCrit.lean`](lean/PrimorialRhCrit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abdelhai Doukali ([arXiv:2612.05104](https://arxiv.org/abs/2612.05104), *A Restricted Primorial Criterion Equivalent to the Riemann Hypothesis*) study A Restricted Primorial Criterion Equivalent to the Riemann Hypothesis.

## Our Verified Contribution

1. **Universal Primorial Step Strictness proving multiplying any positive primorial `1 <= P` by a prime `2 <= p` strictly enlarges `P < p * P` with exact increment `p * P - P = (p - 1) * P` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Restricted Primorial Riemann-Hypothesis Step-Growth Law) (Python `0/0/0`, `8b7a0719403d330b`):** exact-Q/integer verification.
