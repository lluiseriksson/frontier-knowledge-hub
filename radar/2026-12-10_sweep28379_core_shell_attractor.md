# Sweep #28379 — Regularity of the global attractor for reaction-diffusion transport of oxygen in a core--shell geometry (`arXiv:2612.08642`, Cycle #3253)

- **Date:** 2026-12-10
- **Paper:** *Regularity of the global attractor for reaction-diffusion transport of oxygen in a core--shell geometry*, `arXiv:2612.08642` (`Analysis of PDEs / Dynamical Systems (math.AP; math.DS)`)
- **Contribution:** [#25508 — `contributions/2026-12-10_core_shell_attractor/NOTE.md`](../contributions/2026-12-10_core_shell_attractor/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28284` | **Verifier SHA-256:** `e231b41da6dde150ec24ce0e8a3fda38301ca54f06d5ad10764bd9ce022eaec4`
- **Verification:** **CLEAN PASS** — `python -W error verify_core_shell_attractor.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoreShellAttractor.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q reaction-diffusion interface suites confirming transmission flux balance 1, energy coercivity 3/2 >= 5/4, and Lipschitz core consumption kinetics
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_form_coercive, flux_transmission_jump_zero, and shell_core_partition_sum (ALL_ZERO_BAD)
