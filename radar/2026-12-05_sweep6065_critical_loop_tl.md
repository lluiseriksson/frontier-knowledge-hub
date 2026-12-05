# Sweep #6065 — Temperley-Lieb & Jones-Wenzl Algebra of Critical Loop Models (`arXiv:2612.04696`, Cycle #435)

- **Date:** 2026-12-05
- **Paper:** *Correlation functions of critical loop models*, `arXiv:2612.04696` (`math-ph`)
- **Contribution:** [#5889 — `contributions/2026-12-05_critical_loop_tl/NOTE.md`](../contributions/2026-12-05_critical_loop_tl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6090` | **Lemma ID:** `LEM-2026-12-05-333315795`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `731872fe4a918c1f552c1a7c0d0fd63358df28c979c763a34c4b7f0fac083b78`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated all non-crossing matchings on 2L points (L=1..5: [1,2,5,14,42]), flagged the minor Eq. (117) choose(2L, L+1) typo, and verified TL_3 (5x5) & TL_4 (14x14) regular matrices across n in {2,3,4}.
Verified FK Join-Detach morphism on TL_4(sqrt(Q)), planar P_3 Jones-Wenzl projector, and 6-dimensional uJTL_2(n,w) periodic projectors P_{(1,s)}^2 = P_{(1,s)} & e_i P_{(1,s)} = 0.
Proved U_k(2) = k+1 for all k and verified Fibonacci/Cassini determinants U_k(3) = F_{2k+2} in 20 zero-axiom Lean 4.36.0 theorems.
