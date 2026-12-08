# Sweep #19302 — Finite-Mesh Union Confidence Bands & Exact Tail-Index Second-Order Bias Factor (`arXiv:2612.08077`, Cycle #1740)

- **Date:** 2026-12-08
- **Paper:** *Selection-valid inference for the tail index under second-order bias without estimating the second-order parameter*, `arXiv:2612.08077` (`Mathematical Statistics, Extreme Value Theory & Selection-Valid Inference (math.ST)`)
- **Contribution:** [#17911 — `contributions/2026-12-08_selection_valid_tail_index_union_band/NOTE.md`](../contributions/2026-12-08_selection_valid_tail_index_union_band/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19332` | **Lemma ID:** `LEM-2026-12-08-333317099`
- **Verification:** **CLEAN PASS** — python -W error verify_selection_valid_tail_index_union_band.py -> CHECKS=58/58, OVERALL: ALL PASS; lean -DwarningAsError=true SelectionValidTailIndexUnionBand.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `5cd6092bd1cd990e2b0d9f96fcaab47040822dd6a76de353211183c246a99960`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Hill relative bias factor F(rho, rho') = (1-rho')*(rho'-rho)/(rho'*(1-rho-rho')) (`lem:beta`): zero at rho'=rho, negative for over-correction, inside (0,1) for under-correction
Verified uniform finite-mesh union band coverage bounds (`thm:uniform`, `cor:uniform`, `prop:tight`): 1 - phi_M >= 1 - pi_1 - pi_L >= 1 - alpha - (q_1 + q_L)/2 and endpoint calibration
Formalized constructive under-correction margin a*(1+2b), Bonferroni endpoint union bounds, hull interval width domination, and min/max bracketing across 20 Lean 4.36.0 theorems
