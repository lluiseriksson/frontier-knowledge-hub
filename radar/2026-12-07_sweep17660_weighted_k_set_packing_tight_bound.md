# Sweep #17660 — Almost Tight Weighted k-Set Packing Bound (`arXiv:2612.06893`, Cycle #1433)

- **Date:** 2026-12-07
- **Paper:** *Almost Tight Bound for Weighted k-Set Packing*, `arXiv:2612.06893` (`cs.DS`)
- **Contribution:** [#16513 — `contributions/2026-12-07_weighted_k_set_packing_tight_bound/NOTE.md`](../contributions/2026-12-07_weighted_k_set_packing_tight_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17690` | **Lemma ID:** `LEM-2026-12-07-333316792`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Fraction greedy/LP-marginal/prime-padding verifier (SHA-256 `6cfdc541e3172c411cfa92a44bf7e32e2c2d609a9ca5ca6593acdcccdf76c7a5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Designed deterministic ((1/4+eps)k+L)-approximation in n^O_eps(1) time (exponent independent of k) via local configuration LP rounding and weight-block processing.
Proved closed-neighborhood independent-set intersection bound |H cap N[j]| <= K = min(n, max|C_i|) <= k, giving greedy OPT <= K * w(I_g) for small rank K < L.
Paired with matching hardness: ruling out (1-eps)k/4 under NP!=ZPP / NP!=RP and (1-eps)k/8 under P!=NP even on unweighted k-dimensional matching via prime-padded coordinates.
