# formal-papers-2026: Contractive Iteration Principle for Fixed Point Convergence (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Vasil Zhelinski), [github:google-deepmind/formal-papers-2026/2601.10669](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10669)
- **Date (UTC):** 2026-12-10T10:13:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c151e0c69d97e22e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_contractive_fixed_point.py`](src/verify_gdm_contractive_fixed_point.py), [`lean/GdmContractiveFixedPoint.lean`](lean/GdmContractiveFixedPoint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10669](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10669)) formalizes Vasil Zhelinski's necessary and sufficient contractive iteration fixed-point convergence principle in Lean 4.

## Our Verified Contribution

1. **Universal Metric Contraction Deficit Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Contractive Iteration Audit (Python `0/0/0`, `c151e0c69d97e22e`):** exact rational/integer audit.
