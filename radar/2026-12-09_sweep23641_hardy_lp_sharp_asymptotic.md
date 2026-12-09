# Sweep #23641 — Exact Asymptotic Behaviour of the Sharp Constant and Almost Extremisers for Hardy's Inequality in L_p (`arXiv:2612.10593`, Cycle #2520)

- **Date:** 2026-12-09
- **Paper:** *Exact Asymptotic Behaviour of the Sharp Constant and Almost Extremisers for Hardy's Inequality in L_p*, `arXiv:2612.10593` (`Classical Analysis, Sharp Hardy L_p Constant & Asymptotics (math.CA)`)
- **Contribution:** [#21410 — `contributions/2026-12-09_hardy_lp_sharp_asymptotic/NOTE.md`](../contributions/2026-12-09_hardy_lp_sharp_asymptotic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23546` | **Verifier SHA-256:** `fd829fcdc7590ddb8a416d2f6e4a83a55ab9d080bf4f6288541494475e948377`
- **Verification:** **CLEAN PASS** — `python -W error verify_hardy_lp_sharp_asymptotic.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true HardyLpSharpAsymptotic.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q discrete Hardy L_2 sums, decreasing (p/(p-1))^p hierarchy, and finite-interval constant corrections
- Formalized 20 Init-only Lean 4.36.0 theorems including discrete_hardy_two_terms, interval_shift_inv, and sub_constant_strict_gap (ALL_ZERO_BAD)
