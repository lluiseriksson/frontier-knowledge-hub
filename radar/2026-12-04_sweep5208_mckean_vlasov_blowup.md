# Sweep #5208 — McKean-Vlasov Blow-Up & Maximal Solutions (`arXiv:2612.05685`, Cycle #397)

- **Date:** 2026-12-04
- **Paper:** *Quantitative Blow-Up and Maximal Solutions for McKean--Vlasov Diffusions*, `arXiv:2612.05685` (`math.PR`)
- **Contribution:** [#5063 — `contributions/2026-12-04_mckean_vlasov_blowup/NOTE.md`](../contributions/2026-12-04_mckean_vlasov_blowup/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5233` | **Lemma ID:** `LEM-2026-12-04-333315757`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `116d7cd736c8ba26c26e118f8b489ba39dd6022c0626a9da8f3b41badb424f58`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 24 exact rational covariance ensembles for generalized SVGD second-moment generator 2*lam0*m + 2*lam1*Tr(S^2) + sigma^2*d and Fig. 8.1 diag(1/2,1/3,1/6) (m0=1, Tr(S0^2)=7/18 in [1/3,1]).
Audited Table 1 Cases 1-4 via float-free rational Taylor/atanh enclosures: confirmed T^*_{3,hi} < 1/(2*lam1*m0) strictly for d=1 across 6 rational-radical parameter tuples and Riccati eigenvalue blow-up acceleration for all sigma>0.
Verified Prop. dis1 dual inequality ||x|^p-|y|^p| <= p(1+|x|^(p-1)+|y|^(p-1))|x-y|, Prop. finite-th7 4th-moment Gronwall bound, and formalized 20 constructive Lean 4.36.0 theorems (0 Classical.choice, 6,900 milestone).
