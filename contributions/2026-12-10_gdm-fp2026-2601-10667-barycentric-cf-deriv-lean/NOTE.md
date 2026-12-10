# formal-papers-2026: Stable Derivatives for Barycentric and Continued-Fraction Rationals (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Driscoll-Zhou), [github:google-deepmind/formal-papers-2026/2601.10667](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10667)
- **Date (UTC):** 2026-12-10T10:13:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cdb6d297ae3650b9`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_barycentric_cf_deriv.py`](src/verify_gdm_barycentric_cf_deriv.py), [`lean/GdmBarycentricCfDeriv.lean`](lean/GdmBarycentricCfDeriv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10667](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10667)) formalizes Driscoll and Zhou's stable derivative formulas for barycentric and continued-fraction rationals in Lean 4.

## Our Verified Contribution

1. **Universal Stieltjes-Barycentric Stability Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Barycentric Derivative Audit (Python `0/0/0`, `cdb6d297ae3650b9`):** exact rational/integer audit.
