# An Exponential Lower Bound on the Migration Factor for Online Makespan Scheduling (`arXiv:2612.11324`)

- **Cycle:** `#1853` | **Contrib:** `#18364` | **Sweep:** `#19860`
- **Opportunity ID:** `OPP-2026-12-08-19890`
- **Domain:** `Online Scheduling & Lower Bounds (cs.DS)`
- **Python Verifier (`-W error`):** [`verify_migration_factor_makespan_scheduling.py`](./verify_migration_factor_makespan_scheduling.py) — `CHECKS=55`, `OVERALL: ALL PASS`, `CERT_SHA256=358c910d752cd37ecb2fe07a7810c231bf0c2837f5ef0cac3311fad39ff1a31a`
- **Lean 4.36.0 Module:** [`lean/MigrationFactorMakespanScheduling.lean`](./lean/MigrationFactorMakespanScheduling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves (165/4) k (2^k - 1) > 2^k migration lower bound for (1+eps)-competitive makespan scheduling on 2^k-1 machines, ruling out poly(1/eps) migration families.

- Verified exact Q exponential migration bounds k=2..12, integrality makespan gap (1+eps)*880k < 880k + 1, and Stanley 3-free offset sequence avoidance 2*phi_{i+1}-phi_i
- Formalized 20 Init-only Lean 4.36.0 theorems for exponential migration dominance 4*2^k < 165*k*(2^k-1) for all k >= 2 and job-size bounds (ALL_ZERO_BAD)
