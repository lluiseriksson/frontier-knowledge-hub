# Sweep #9823 — Decomposition Relations Alone Present the Goncharov Lie Coalgebra (`arXiv:2609.02307`, Cycle #716)

- **Date:** 2026-12-05
- **Paper:** *The decomposition relations alone present the Goncharov Lie coalgebra*, `arXiv:2609.02307` (`Algebraic K-Theory, Mixed Tate Motives & Polylogarithm Coalgebras`)
- **Contribution:** [#9439 — `contributions/2026-12-05_goncharov_lie_decomposition_only/NOTE.md`](../contributions/2026-12-05_goncharov_lie_decomposition_only/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9853` | **Lemma ID:** `LEM-2026-12-05-333316075`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_goncharov_lie_decomposition_only.py`, `-W error`, 41 exact spanning-tree/star-shuffle/binomial checks, sha256 `e2bd5fab873e38d2cf171dd7ede0be35316daac7010a2e78164238116e1ef577`) + Lean 4.36.0 (`GoncharovLieDecompositionOnly.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e2bd5fab873e38d2cf171dd7ede0be35316daac7010a2e78164238116e1ef577`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Minimal correlator presentation (`Main Theorem xwzp4u`): eliminates homogeneity, cyclic symmetry, and ALL shuffle relations from Kupers-Rudenko-Sierra's presentation of `G_n(F)`, leaving the decomposition relation alone.
- Universal spanning-tree symbol (`Definition xui4oi, xz6z6l`): symbolically verified up to `n = 5` that every monomial of `S_n(0, ..., n)` is an ordered spanning tree on `{0, ..., n}` with coefficient `+/- 1`.
- Star shuffle identity (`Lemma star`): verified exact equality `st_j S_n = (-1)^{n+j} s_0 s_j otimes (L_j shuffle R_j)` with `binom(n-1, j-1)` shuffled interleavings summing to `2^{n-1}`.
