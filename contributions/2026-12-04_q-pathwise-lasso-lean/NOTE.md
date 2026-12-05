# Gate-Level Implementation of the Quantum Pathwise Lasso: Constructive Lean 4 Universal Clifford+T Circuit Overhead proving any non-Clifford circuit with `1 <= gT` T-gates satisfies `gClif < gClif + gT` with exact Clifford count recovery `(gClif + gT) - gT = gClif`

- **Original Paper:** Nausherwan Malik, Muhammad Faryad, Tushar Vaidya, [arXiv:2612.05447](https://arxiv.org/abs/2612.05447)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c1440d6d6bc4206f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_q_pathwise_lasso.py`](src/verify_q_pathwise_lasso.py), [`lean/QPathwiseLasso.lean`](lean/QPathwiseLasso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nausherwan Malik, Muhammad Faryad, Tushar Vaidya ([arXiv:2612.05447](https://arxiv.org/abs/2612.05447), *Gate-Level Implementation of the Quantum Pathwise Lasso*) study Gate-Level Implementation of the Quantum Pathwise Lasso.

## Our Verified Contribution

1. **Universal Clifford+T Circuit Overhead proving any non-Clifford circuit with `1 <= gT` T-gates satisfies `gClif < gClif + gT` with exact Clifford count recovery `(gClif + gT) - gT = gClif` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Pathwise-Lasso Clifford+T Gate-Budget Conservation) (Python `0/0/0`, `c1440d6d6bc4206f`):** exact-Q/integer verification.
