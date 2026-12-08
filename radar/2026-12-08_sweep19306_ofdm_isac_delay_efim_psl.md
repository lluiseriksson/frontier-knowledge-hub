# Sweep #19306 — Schur-Complement Delay EFIM Concavity & Cutting-Plane Peak-Sidelobe Control (`arXiv:2612.08062`, Cycle #1744)

- **Date:** 2026-12-08
- **Paper:** *Exact Delay EFIM and Cutting-Plane Peak-Sidelobe Control for OFDM-ISAC Power Allocation*, `arXiv:2612.08062` (`Signal Processing, Information Theory & Convex Optimization (eess.SP, cs.IT)`)
- **Contribution:** [#17915 — `contributions/2026-12-08_ofdm_isac_delay_efim_psl/NOTE.md`](../contributions/2026-12-08_ofdm_isac_delay_efim_psl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19336` | **Lemma ID:** `LEM-2026-12-08-333317103`
- **Verification:** **CLEAN PASS** — python -W error verify_ofdm_isac_delay_efim_psl.py -> CHECKS=13/13, OVERALL: ALL PASS; lean -DwarningAsError=true OfdmIsacDelayEfimPsl.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `74a8a89b7aa60a335bbf8085a482bf7c3345761cc7700a5a6e7071c21322238d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact unknown-amplitude delay EFIM identity G(P) = S_2 - S_1^2/S_0 = sum P_k (f_k - bar_f)^2 <= S_2, single-tone collapse G(P)=0 when S_2=40, and perspective Jensen concavity
Verified spectral-centroid equality condition G(P) = S_2 iff S_1 = 0, relative modeling gap formula S_1^2/(S_0*S_2), and monotone feasible shrinkage under dense-grid PSL cutting planes
Formalized two-subcarrier Schur identity (p0+p1)*(p0*f0^2+p1*f1^2) - (p0*f0+p1*f1)^2 = p0*p1*(f0-f1)^2, single-tone collapse, and PSD gap bounds across 20 Lean 4.36.0 theorems
