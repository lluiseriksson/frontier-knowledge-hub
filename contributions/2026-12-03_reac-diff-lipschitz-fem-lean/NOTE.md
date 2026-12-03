# Convergence and unified error analysis of reaction-diffusion with Lipschitz reaction via nonstandard FEMs: Constructive Lean 4 Universal Inductive Discrete Gronwall Error Bound (e_k <= G^k * e_0) & Lipschitz Composition Bound

- **Original Paper:** Gopikrishnan Chirappurathu Remesan, Gokul Santhosh, [arXiv:2612.01932](https://arxiv.org/abs/2612.01932)
- **Date (UTC):** 2026-12-03T17:03:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8373ce934a4ab640`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reac_diff_lipschitz_fem.py`](src/verify_reac_diff_lipschitz_fem.py), [`lean/ReacDiffLipschitzFem.lean`](lean/ReacDiffLipschitzFem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Gopikrishnan Chirappurathu Remesan, Gokul Santhosh ([arXiv:2612.01932](https://arxiv.org/abs/2612.01932), *Convergence and unified error analysis of reaction-diffusion with Lipschitz reaction via nonstandard FEMs*) unify semi- and fully-discrete error analysis of backward Euler + Crouzeix-Raviart/dG for semilinear Lipschitz reaction-diffusion equations with rough sources.

## Our Verified Contribution

1. **Universal Inductive Discrete Gronwall Error Bound (e_k <= G^k * e_0) & Lipschitz Composition Bound (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 10-Step Discrete Gronwall Growth Audit (Python `0/0/0`, `8373ce934a4ab640`):** exact-Q/integer verification.
