# Sweep #20618 — Successful Trajectories Are Not Enough: Understanding Model-Dependent RL in Compositional Reasoning (`arXiv:2612.11363`, Cycle #2166)

- **Date:** 2026-12-08
- **Paper:** *Successful Trajectories Are Not Enough: Understanding Model-Dependent RL in Compositional Reasoning*, `arXiv:2612.11363` (`Compositional RL & Structural State Aliasing (cs.AI)`)
- **Contribution:** [#18832 — `contributions/2026-12-08_grpo_aliasing_total_variation/NOTE.md`](../contributions/2026-12-08_grpo_aliasing_total_variation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20648` | **Verifier SHA-256:** `c0fe8530a55c52c7ea24141c66d9c07b40b11f9ef932f48fb137fdeac92d88b2`
- **Verification:** **CLEAN PASS** — `python -W error verify_grpo_aliasing_total_variation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GrpoAliasingTotalVariation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q structural-retrieval mixtures confirming simplex conservation and exact TV(P_A, P_B) <= rho contraction
- Formalized 20 Init-only Lean 4.36.0 theorems including mixEntry_diff_eq, mixDiff_le_rho, and jLocalAvg_const (ALL_ZERO_BAD)
