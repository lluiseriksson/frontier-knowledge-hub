# HPC Navigator: A Researcher's App for Using Shared GPU Clusters with AI Agents: Constructive Lean 4 Universal quota-admission invariant proving scheduler-gated GPU job admission (`if used + req <= cap then used + req else used`) never exceeds cluster capacity `cap` across arbitrary job-request sequences

- **Original Paper:** Sebastian Haan, [arXiv:2612.00960](https://arxiv.org/abs/2612.00960)
- **Date (UTC):** 2026-12-04T02:34:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`592165af2e68d5b3`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_hpc_gpu_quota_gate.py`](src/verify_hpc_gpu_quota_gate.py), [`lean/HpcGpuQuotaGate.lean`](lean/HpcGpuQuotaGate.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastian Haan ([arXiv:2612.00960](https://arxiv.org/abs/2612.00960), *HPC Navigator: A Researcher's App for Using Shared GPU Clusters with AI Agents*) study HPC Navigator: A Researcher's App for Using Shared GPU Clusters with AI Agents.

## Our Verified Contribution

1. **Universal quota-admission invariant proving scheduler-gated GPU job admission (`if used + req <= cap then used + req else used`) never exceeds cluster capacity `cap` across arbitrary job-request sequences (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HPC Navigator Scheduler-Enforced Shared GPU Quota Safety Invariant) (Python `0/0/0`, `592165af2e68d5b3`):** exact-Q/integer verification.
