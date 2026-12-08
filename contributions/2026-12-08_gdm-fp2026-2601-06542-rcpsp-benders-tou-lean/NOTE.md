# formal-papers-2026: RCPSP with Energy Tariffs and Benders Decomposition (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Juvigny-Novak-Mandik-Hanzalek), [github:google-deepmind/formal-papers-2026/2601.06542](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06542)
- **Date (UTC):** 2026-12-08T11:31:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`72a44fbc7f48d630`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_rcpsp_benders_tou.py`](src/verify_gdm_rcpsp_benders_tou.py), [`lean/GdmRcpspBendersTou.lean`](lean/GdmRcpspBendersTou.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06542](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06542)) formalizes Juvigny, Novak, Mandik, and Hanzalek's logic-based Benders decomposition for RCPSP with time-of-use tariffs in Lean 4.

## Our Verified Contribution

1. **Universal Benders Master-Subproblem Cost Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q RCPSP Benders Cost Audit (Python `0/0/0`, `72a44fbc7f48d630`):** exact-Q/integer verification.
