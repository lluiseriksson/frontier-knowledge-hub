# Sweep #18173 — MKS Disk & Loop-Soup Crossings (`arXiv:2612.08603`, Cycle #1501)

- **Date:** 2026-12-08
- **Paper:** *Malliavin-Kontsevich-Suhov measures on the disk and the crossing probability for Brownian loop soups*, `arXiv:2612.08603` (`Conformal Probability / Brownian Loop Soups (math.PR)`)
- **Contribution:** [#17001 — `contributions/2026-12-08_mks_disk_brownian_loop_soup/NOTE.md`](../contributions/2026-12-08_mks_disk_brownian_loop_soup/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18203` | **Lemma ID:** `LEM-2026-12-08-333316860`
- **Verification:** **CLEAN PASS** — python -W error verify_mks_disk_crossing.py -> CHECKS=43/43, OVERALL: ALL PASS; lean -DwarningAsError=true MksDiskBrownianLoopSoup.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `0e1b0bf8a1dc48de802032253182851ad6e046e6811b7eb70403b42ac4fb950c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Two-sided up-to-constants Brownian loop-soup crossing bounds C_2 |log eps|^{-1+c/2} <= P(dU <-> eps D) <= C_1 |log eps|^{-1+c/2} across c in (0, 1]
Exact MKS disk limit weight (1 - c/2)^{-1} in [1, 2] and polar-set zero-mass implication cor:polar
Koebe 1/4 distortion bridge and c=1 identity lam0*pi*C_U = sin(pi*c/2)*mu_D^0[l notsubset U]
