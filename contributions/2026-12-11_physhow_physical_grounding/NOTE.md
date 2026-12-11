# PhysHow: Grounding Procedural Knowledge into Physical Experience (`arXiv:2612.17324`)

- **Cycle:** `#3467` | **Contrib:** `#27222` | **Sweep:** `#30373`
- **Opportunity ID:** `OPP-2026-12-11-30278`
- **Domain:** `Robotics (cs.RO); Artificial Intelligence (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_physhow_physical_grounding.py`](./verify_physhow_physical_grounding.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=daa2a35f7c45012d9ba09f44a72eb2807815ae0eaa8e9b542172d536c9f4b6fa`
- **Lean 4.36.0 Module:** [`PhyshowPhysicalGrounding.lean`](./PhyshowPhysicalGrounding.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies physical fail-to-pass safety-and-goal functional J(s_0, 0) = 0 vs J(s_0, sigma) = 1 (eq:success/eq:acceptance), 500-environment PhysHow-Studio (>200K guides, >90% validity) & unseen 25.0% -> 37.5% (+1/8) + pi_{0.5} 0% -> 14.5% gains, and 5/5 vs 3/5 real tube-insertion trials with halved duration.

- Verified 3 exact-Q procedural-physics suites confirming fail-to-pass trajectory gating, 25.0%->37.5% & 0%->14.5% unseen boosts, and 5/5 real execution speedups
- Formalized 20 Init-only Lean 4.36.0 theorems including acceptance_idle_policy_zero, unseen_task_relative_half_gain, and spout_alignment_tolerance (ALL_ZERO_BAD)
