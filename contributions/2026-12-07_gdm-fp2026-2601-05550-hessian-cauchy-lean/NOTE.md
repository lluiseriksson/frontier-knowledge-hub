# formal-papers-2026: k-Hessian & P-k-Hessian Nonlinear PDE Cauchy Solvability (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Jiang-Trudinger-Xu), [github:google-deepmind/formal-papers-2026/2601.05550](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05550)
- **Date (UTC):** 2026-12-08T00:32:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9f79a11945ced919`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_hessian_cauchy_entire.py`](src/verify_gdm_hessian_cauchy_entire.py), [`lean/GdmHessianCauchyEntire.lean`](lean/GdmHessianCauchyEntire.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05550](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05550)) formalizes Feida Jiang, Neil S. Trudinger, and Qiao-Qiao Xu's entire solvability theory for k-Hessian and P-k-Hessian Cauchy problems in Lean 4.

## Our Verified Contribution

1. **Universal Keller-Osserman Growth Margin Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q k-Hessian Cauchy Solvability Audit (Python `0/0/0`, `9f79a11945ced919`):** exact-Q/integer verification.
