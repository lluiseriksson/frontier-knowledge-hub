# Sweep #2655 — HPC Navigator: A Researcher's App for Using Shared GPU Clusters with AI Agents: Constructive Lean 4 Universal quota-admission invariant proving scheduler-gated GPU job admission (`if used + req <= cap then used + req else used`) never exceeds cluster capacity `cap` across arbitrary job-request sequences (`arXiv:2612.00960`)

- **Date (UTC):** 2026-12-04T02:34:25Z
- **Original author(s):** Sebastian Haan ([arXiv:2612.00960](https://arxiv.org/abs/2612.00960))
- **Contribution:** `contributions/2026-12-03_hpc-gpu-quota-gate-lean` (#2580)
- **Verification:** Python `0/0/0` (`592165af2e68d5b3`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal quota-admission invariant proving scheduler-gated GPU job admission (`if used + req <= cap then used + req else used`) never exceeds cluster capacity `cap` across arbitrary job-request sequences (Lean 4 `3/3`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HPC Navigator Scheduler-Enforced Shared GPU Quota Safety Invariant) (`0/0/0`):** exact arithmetic audit (`592165af2e68d5b3`).
