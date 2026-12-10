# formal-papers-2026: A Recovery-Based Error Indicator for Finite Difference Methods (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Sindy-Buffa et al.), [github:google-deepmind/formal-papers-2026/2601.11308](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11308)
- **Date (UTC):** 2026-12-10T16:29:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b99903e3f19cf314`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_recovery_fd_error.py`](src/verify_gdm_recovery_fd_error.py), [`lean/GdmRecoveryFdError.lean`](lean/GdmRecoveryFdError.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11308](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11308)) formalizes Sindy, Buffa et al.'s recovery-based a-posteriori error indicator for finite difference methods in Lean 4.

## Our Verified Contribution

1. **Universal Finite-Difference Recovery Efficiency Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q FD Recovery Error Audit (Python `0/0/0`, `b99903e3f19cf314`):** exact rational/integer audit.
