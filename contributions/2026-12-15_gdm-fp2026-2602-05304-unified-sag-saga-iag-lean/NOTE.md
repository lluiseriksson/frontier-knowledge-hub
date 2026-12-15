# formal-papers-2026: Unified Convergence of SAG, SAGA, and IAG (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Zhu-Heath-Mitra), [github:google-deepmind/formal-papers-2026/2602.05304](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05304)
- **Date (UTC):** 2026-12-15T23:33:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9183870eb1c29eb6`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_unified_sag_saga_iag.py`](src/verify_gdm_unified_sag_saga_iag.py), [`lean/GdmUnifiedSagSagaIag.lean`](lean/GdmUnifiedSagSagaIag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05304](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05304)) formalizes Zhu, Heath, and Mitra's unified convergence analysis of SAG, SAGA, and IAG algorithms in Lean 4.

## Our Verified Contribution

1. **Universal Variance-Reduced Gradient Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Unified SAG SAGA IAG Audit (Python `0/0/0`, `9183870eb1c29eb6`):** exact rational/integer audit.
