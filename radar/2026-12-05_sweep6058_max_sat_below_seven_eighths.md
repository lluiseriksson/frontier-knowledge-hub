# Sweep #6058 — No Polynomial-Time 7/8-Approximation for MAX SAT (`arXiv:2611.38240`, Cycle #428)

- **Date:** 2026-12-05
- **Paper:** *No polynomial-time 7/8-approximation algorithm for MAX SAT, assuming UGC and P != NP*, `arXiv:2611.38240` (`cs.CC`)
- **Contribution:** [#5882 — `contributions/2026-12-05_max_sat_below_seven_eighths/NOTE.md`](../contributions/2026-12-05_max_sat_below_seven_eighths/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6083` | **Lemma ID:** `LEM-2026-12-05-333315788`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `2cd59566f02e2babc1a08ad4a61433869a2eaa6bb28829ab386f544cdb7b0d39`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Audited Table T-HZ (Halperin-Zwick MAX {1,4}-SAT) over Q(sqrt(17)): verified a=(4+sqrt(17))/15, b=1/5 gives det(C)=0, c_XX=7/15, c_YY=1/5, and exact marginal consistency.
Verified Table T-five (MAX {1,3,4,5}-SAT, w=(32,19,57,26)) over Q(sqrt(13)): 9a^2-4a-1=0 gives det(C)=0, unit completions 5/9+4/9=1 & 1/3+2/3=1, and valid non-negative local distributions.
Proved via 4,000 zero-float rational subintervals of [0,1] that ratio_ub <= 57281784157468837963/65518297333760000000 < 8744/10000 < 7/8, formalized in 20 zero-axiom Lean 4.36.0 theorems.
