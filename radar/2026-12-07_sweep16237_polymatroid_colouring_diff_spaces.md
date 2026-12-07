# Sweep #16237 — Lattice Polymatroid Presentations & Difference Spaces (`arXiv:2612.06942`, Cycle #1345)

- **Date:** 2026-12-07
- **Paper:** *Lattice Analogues of Vertex Colouring: From Hypergraphs to Rank-Metric Codes*, `arXiv:2612.06942` (`math.CO/cs.IT`)
- **Contribution:** [#15190 — `contributions/2026-12-07_polymatroid_colouring_diff_spaces/NOTE.md`](../contributions/2026-12-07_polymatroid_colouring_diff_spaces/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16267` | **Lemma ID:** `LEM-2026-12-07-333316704`
- **Verification:** **CLEAN PASS** — 511/511 exact F_p rank, join-preservation, and polymatroid closure checks pass (SHA-256 `8ea9a795d5d703de69189f15934da52ffae453839525f7b63f239c66cf009edc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively verified Lemma lem:difference-spaces over F_2 and F_3 for Bell(4)=15 partitions: Diff_{F,V} is injective, preserves joins, and dim Diff = r(sigma) = n - |sigma|.
- Exhaustively verified Lemma lem:polymatroid-closure and Galois presentation xi^R xi(X) = cl_P(X) over integral U_{4,8} rank-preserving closure across all 16 subsets.
- Verified affine rank monotonicity over F_3^2 across all 15 partition blocks.
