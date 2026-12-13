# formal-papers-2026: Constrained MARL for Coexisting TN-NTN Resource Allocation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Le-Vu et al.), [github:google-deepmind/formal-papers-2026/2601.13883](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13883)
- **Date (UTC):** 2026-12-13T04:06:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`64b89f5ca1f9810b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_marl_tn_ntn_alloc.py`](src/verify_gdm_marl_tn_ntn_alloc.py), [`lean/GdmMarlTnNtnAlloc.lean`](lean/GdmMarlTnNtnAlloc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.13883](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13883)) formalizes Le, Vu et al.'s constrained multi-agent RL resource allocation for TN-NTN coexistence in Lean 4.

## Our Verified Contribution

1. **Universal Primal-Dual Spectrum-Interference Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q MARL TN-NTN Allocation Audit (Python `0/0/0`, `64b89f5ca1f9810b`):** exact rational/integer audit.
