# Sweep #17211 — Borel Coloring Ordered Planes (`arXiv:2612.06963`, Cycle #1429)

- **Date:** 2026-12-07
- **Paper:** *A subquadratic bound for Borel coloring of digraphs of bounded out-degree*, `arXiv:2612.06963` (`math.LO`)
- **Contribution:** [#16099 — `contributions/2026-12-07_borel_coloring_ordered_planes/NOTE.md`](../contributions/2026-12-07_borel_coloring_ordered_planes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17241` | **Lemma ID:** `LEM-2026-12-07-333316788`
- **Verification:** **CLEAN PASS** — verify_borel_coloring_ordered_planes.py checked all p^2 ordered F_p^3 plane words for p=3 (9 words) and p=5 (25 words) proving max LCS <= 2 plus Bukh-Ma bound 14 <= 18 (SHA-256 `e40e26999a68c245b2fb35a70c0389cf546a01d4e318616a6f5be544c7bc0571`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized structural `lcs` (`lcs_self`, `lcs_nil_left/right`), coloring threshold monotonicity `colorThreshold_mono_N`, and exact Bukh-Ma algebraic bound `runBound (4*B^2) B (4*B) = 6*B` in zero-axiom Lean 4.36.0.
- Exhaustively checked all pairs of `p^2` ordered plane words `V_{t,a}` over `F_p^3` for `p = 3` (`36` pairs) and `p = 5` (`300` pairs), confirming `max LCS = 2` (`lem:planes`).
- Verified Bukh-Ma run-word bound `LCS(T_1, T_2) = 14 <= 18 = M/B + 2M/H` (`lem:runs`).
