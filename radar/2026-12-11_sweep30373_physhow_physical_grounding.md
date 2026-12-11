# Sweep #30373 — PhysHow: Grounding Procedural Knowledge into Physical Experience (`arXiv:2612.17324`, Cycle #3467)

- **Date:** 2026-12-11
- **Paper:** *PhysHow: Grounding Procedural Knowledge into Physical Experience*, `arXiv:2612.17324` (`Robotics (cs.RO); Artificial Intelligence (cs.AI)`)
- **Contribution:** [#27222 — `contributions/2026-12-11_physhow_physical_grounding/NOTE.md`](../contributions/2026-12-11_physhow_physical_grounding/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30278` | **Verifier SHA-256:** `daa2a35f7c45012d9ba09f44a72eb2807815ae0eaa8e9b542172d536c9f4b6fa`
- **Verification:** **CLEAN PASS** — `python -W error verify_physhow_physical_grounding.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PhyshowPhysicalGrounding.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q procedural-physics suites confirming fail-to-pass trajectory gating, 25.0%->37.5% & 0%->14.5% unseen boosts, and 5/5 real execution speedups
- Formalized 20 Init-only Lean 4.36.0 theorems including acceptance_idle_policy_zero, unseen_task_relative_half_gain, and spout_alignment_tolerance (ALL_ZERO_BAD)
