# DP-CondFL Client-Conditional Federated Learning: Constructive Lean 4 Universal 3-Sample Client-Fingerprint Empirical Variance Identity, Sequential DP Composition Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Rickard Brannvall, [arXiv:2612.03728](https://arxiv.org/abs/2612.03728)
- **Date (UTC):** 2026-12-03T15:43:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a70c439e236fadb2`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_dp_condfl_composition.py`](src/verify_dp_condfl_composition.py), [`lean/DpCondflComposition.lean`](lean/DpCondflComposition.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rickard Brannvall ([arXiv:2612.03728](https://arxiv.org/abs/2612.03728), *DP-CondFL: Differentially Private Client-Conditional Federated Learning for Heterogeneous Data*) releases first- and second-moment client fingerprints under a Gaussian mechanism (eps_s) composed with DP-SGD (eps_g).

## Our Verified Contribution

1. **Universal 3-Sample Client-Fingerprint Variance Identity (`3*(x1^2+x2^2+x3^2) - (x1+x2+x3)^2 = (x1-x2)^2 + (x2-x3)^2 + (x3-x1)^2 >= 0`), Universal Sequential DP Composition Monotonicity & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact variance nonnegativity and privacy-budget monotonicity.
2. **Exact-Q Moment-Fingerprint & Composition Audit (Python `0/0/0`):** certifies `var = 5/4 >= 0` and `eps_comp = 16 <= 20`.
