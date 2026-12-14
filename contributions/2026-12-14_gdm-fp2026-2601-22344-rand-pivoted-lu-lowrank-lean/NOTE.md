# formal-papers-2026: Low-Rank Approximation by Randomly Pivoted LU (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gilles-Wilber), [github:google-deepmind/formal-papers-2026/2601.22344](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22344)
- **Date (UTC):** 2026-12-14T15:25:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d015554e084b152a`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_rand_pivoted_lu_lowrank.py`](src/verify_gdm_rand_pivoted_lu_lowrank.py), [`lean/GdmRandPivotedLuLowrank.lean`](lean/GdmRandPivotedLuLowrank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.22344](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22344)) formalizes Gilles and Wilber's low-rank approximation by randomly pivoted LU in Lean 4.

## Our Verified Contribution

1. **Universal Schur-Complement Pivot Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Randomly Pivoted LU Audit (Python `0/0/0`, `d015554e084b152a`):** exact rational/integer audit.
