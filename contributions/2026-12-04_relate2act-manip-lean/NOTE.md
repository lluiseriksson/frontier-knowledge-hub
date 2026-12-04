# Relate2Act: A Relationship-Conditioned Policy for Long-Horizon Manipulation: Constructive Lean 4 Universal sequential-subtask horizon conservation proving composing three manipulation phases (`h1 + h2 + h3 = H`) bounds each individual phase (`h1 <= H ∧ h2 <= H ∧ h3 <= H`)

- **Original Paper:** Daniel Ekpo, Pranav Puranik, Prateksha Udhayanan, Anubhav Gupta, Pulkit Kumar, Abhinav Shrivastava, [arXiv:2612.02433](https://arxiv.org/abs/2612.02433)
- **Date (UTC):** 2026-12-04T09:44:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f9a8a58b3ee462de`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_relate2act_manip.py`](src/verify_relate2act_manip.py), [`lean/Relate2actManip.lean`](lean/Relate2actManip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Ekpo, Pranav Puranik, Prateksha Udhayanan, Anubhav Gupta, Pulkit Kumar, Abhinav Shrivastava ([arXiv:2612.02433](https://arxiv.org/abs/2612.02433), *Relate2Act: A Relationship-Conditioned Policy for Long-Horizon Manipulation*) study Relate2Act: A Relationship-Conditioned Policy for Long-Horizon Manipulation.

## Our Verified Contribution

1. **Universal sequential-subtask horizon conservation proving composing three manipulation phases (`h1 + h2 + h3 = H`) bounds each individual phase (`h1 <= H ∧ h2 <= H ∧ h3 <= H`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Relate2Act Long-Horizon Manipulation Subtask-Horizon Composition Law) (Python `0/0/0`, `f9a8a58b3ee462de`):** exact-Q/integer verification.
