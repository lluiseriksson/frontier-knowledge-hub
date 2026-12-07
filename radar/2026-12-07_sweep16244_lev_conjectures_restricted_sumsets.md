# Sweep #16244 — Counterexamples to Lev's Restricted Sumset Conjecture in (Z_4)^d (`arXiv:2612.06900`, Cycle #1352)

- **Date:** 2026-12-07
- **Paper:** *On three conjectures of Lev on restricted sumsets*, `arXiv:2612.06900` (`math.NT/math.CO`)
- **Contribution:** [#15197 — `contributions/2026-12-07_lev_conjectures_restricted_sumsets/NOTE.md`](../contributions/2026-12-07_lev_conjectures_restricted_sumsets/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16274` | **Lemma ID:** `LEM-2026-12-07-333316711`
- **Verification:** **CLEAN PASS** — 1128/1128 exact (Z_4)^3/(Z_4)^4 counterexample, cor:lev, & 2-fold Chowla checks pass (SHA-256 `e4db8c42a6e7a9dc517bdc061f928b28358c82d2cf62881987457600c7be123f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Explicitly constructed and verified Theorem thm:counter in (Z_4)^3 (order 64, gap=1) and (Z_4)^4 (order 256, gap=2): |A|+|B|=|G|, A+B=G, mu=2^{d-1}, |A +_hat B|=|G|-d-1.
- Exhaustively verified eq:lev and cor:lev (|A|+|B| <= |A +_hat B| + |G[2]| + 2 when restricted != full) on Z_9.
- Verified Corollary cor:chowla 2-fold restricted bound |2^ A| >= min(m, 2k-3) for m in {6..12}.
