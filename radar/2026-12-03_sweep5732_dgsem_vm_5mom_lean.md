# Sweep #5732 — Entropy-conservative DGSEM for the multi-fluid 5-moment Vlasov-Maxwell-GLM equations: Constructive Lean 4 Universal Multi-Fluid State-Count Recurrence proving adding one plasma species increases the 5-moment Vlasov-Maxwell-GLM state vector `5 * S + 8` by exact `5` (`5 * (S + 1) + 8 = (5 * S + 8) + 5`) while strictly dominating pure Maxwell-GLM (`8 < 5 * S + 8` for `1 <= S`) (`arXiv:2612.06263`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Daniel Bach, Gregor Gassner ([arXiv:2612.06263](https://arxiv.org/abs/2612.06263))
- **Contribution:** `contributions/2026-12-04_dgsem-vm-5mom-lean` (#5556)
- **Verification:** Python `0/0/0` (`2b85f83630a4e96d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Multi-Fluid State-Count Recurrence proving adding one plasma species increases the 5-moment Vlasov-Maxwell-GLM state vector `5 * S + 8` by exact `5` (`5 * (S + 1) + 8 = (5 * S + 8) + 5`) while strictly dominating pure Maxwell-GLM (`8 < 5 * S + 8` for `1 <= S`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Multi-Fluid 5-Moment Vlasov-Maxwell-GLM Conservative State-Vector Scaling) (`0/0/0`):** exact arithmetic audit (`2b85f83630a4e96d`).
