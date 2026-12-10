# Sweep #26764 — Closing the Replay-Policy Loop: Adaptive Replay Curriculum and Future-Guided Policy Optimization for Online Goal-Conditioned Reinforcement Learning (`arXiv:2612.09383`, Cycle #2973)

- **Date:** 2026-12-10
- **Paper:** *Closing the Replay-Policy Loop: Adaptive Replay Curriculum and Future-Guided Policy Optimization for Online Goal-Conditioned Reinforcement Learning*, `arXiv:2612.09383` (`Reinforcement Learning & Robotics (cs.LG; cs.RO)`)
- **Contribution:** [#24118 — `contributions/2026-12-10_replay_policy_curriculum/NOTE.md`](../contributions/2026-12-10_replay_policy_curriculum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26669` | **Verifier SHA-256:** `4424a05d12f27987e8271f2cb67860bf303ce9acf8ac8eba3c56baaaf1a8534a`
- **Verification:** **CLEAN PASS** — `python -W error verify_replay_curriculum.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReplayPolicyCurriculum.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering trajectory dispersion parallel-axis identities, priority interpolation convex bounds, and rolling window bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including dispersion_parallel_axis_two, convex_priority_lower, and rolling_window_length_bound (ALL_ZERO_BAD)
