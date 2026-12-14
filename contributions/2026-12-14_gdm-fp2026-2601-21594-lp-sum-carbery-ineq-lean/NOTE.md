# formal-papers-2026: Lp Function Sum Inequalities & Carbery's Problems (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Aghajani-Kinnunen), [github:google-deepmind/formal-papers-2026/2601.21594](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21594)
- **Date (UTC):** 2026-12-14T13:47:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a7fac0fa1831867`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_lp_sum_carbery_ineq.py`](src/verify_gdm_lp_sum_carbery_ineq.py), [`lean/GdmLpSumCarberyIneq.lean`](lean/GdmLpSumCarberyIneq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.21594](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21594)) formalizes Aghajani and Kinnunen's Lp sum inequalities for Carbery's problems in Lean 4.

## Our Verified Contribution

1. **Universal Carbery-Lp Sum-Norm Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Carbery Lp-Sum Inequality Audit (Python `0/0/0`, `6a7fac0fa1831867`):** exact rational/integer audit.
