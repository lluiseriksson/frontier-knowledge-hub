# formal-papers-2026: Universal Approximation of Continuous Functionals (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Krylov-Penkin), [github:google-deepmind/formal-papers-2026/2602.03290](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03290)
- **Date (UTC):** 2026-12-15T08:10:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0bad59003f09beca`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_univ_approx_functionals.py`](src/verify_gdm_univ_approx_functionals.py), [`lean/GdmUnivApproxFunctionals.lean`](lean/GdmUnivApproxFunctionals.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.03290](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03290)) formalizes Krylov and Penkin's universal approximation of continuous functionals via linear measurements in Lean 4.

## Our Verified Contribution

1. **Universal Compact-Functional Approximation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Continuous Functional Approximation Audit (Python `0/0/0`, `0bad59003f09beca`):** exact rational/integer audit.
