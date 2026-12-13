# formal-papers-2026: Risk Reversal for Nested Convex Least Squares (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Omar Al-Ghattas), [github:google-deepmind/formal-papers-2026/2601.16041](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16041)
- **Date (UTC):** 2026-12-13T11:51:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11c7fb23cfbf7645`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nested_convex_risk_rev.py`](src/verify_gdm_nested_convex_risk_rev.py), [`lean/GdmNestedConvexRiskRev.lean`](lean/GdmNestedConvexRiskRev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16041](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16041)) formalizes Omar Al-Ghattas's risk reversal for least squares under nested convex constraints in Lean 4.

## Our Verified Contribution

1. **Universal Gaussian-Width Excess-Risk Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Nested Convex Risk Reversal Audit (Python `0/0/0`, `11c7fb23cfbf7645`):** exact rational/integer audit.
