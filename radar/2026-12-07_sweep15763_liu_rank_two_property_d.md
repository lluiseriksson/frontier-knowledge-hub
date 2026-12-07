# Sweep #15763 — Rank-Two Property D in C_n^2 (`arXiv:2612.07936`, Cycle #1316)

- **Date:** 2026-12-07
- **Paper:** *Restricted sums in the prime affine plane and rank-two Property D*, `arXiv:2612.07936` (`math.NT/CO`)
- **Contribution:** [#14741 — `contributions/2026-12-07_liu_rank_two_property_d/NOTE.md`](../contributions/2026-12-07_liu_rank_two_property_d/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15793` | **Lemma ID:** `LEM-2026-12-07-333316675`
- **Verification:** **CLEAN PASS** — 21/21 exact zero-sum DP, group algebra, incidence, and F_p-rank checks pass (SHA-256 `d873e4542b5f0082f8df6cd2045d098b3d60d6cdacf0c617429a0e662a984d39`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified 4n-4 four-point multiplicity-(n-1) avoidance for n=2..5 and exhaustive Property D classification in C_2^2 and C_3^2.
- Verified F_p[X,Y]/(X^p,Y^p) top-degree basis sum X^{p-1} Y^{p-1} (eq:top) for p=5,7,11 and thm:incidence Sigma_5(S)=F_5^2.
- Verified full evaluation rank 10 over cubic bivariate polynomials on 6 conic points (lem:six) mod 7 and mod 11.
