# Regularity of the global attractor for reaction-diffusion transport of oxygen in a core--shell geometry (`arXiv:2612.08642`)

- **Cycle:** `#3253` | **Contrib:** `#25508` | **Sweep:** `#28379`
- **Opportunity ID:** `OPP-2026-12-10-28284`
- **Domain:** `Analysis of PDEs / Dynamical Systems (math.AP; math.DS)`
- **Python Verifier (`-W error`):** [`verify_core_shell_attractor.py`](./verify_core_shell_attractor.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e231b41da6dde150ec24ce0e8a3fda38301ca54f06d5ad10764bd9ce022eaec4`
- **Lean 4.36.0 Module:** [`CoreShellAttractor.lean`](./CoreShellAttractor.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies core-shell transmission interface continuity [u]_Gamma = [b du]_Gamma = 0 (eq:domain, eq:pde), coercive energy floor a(v, v) = 3/2 >= 5/4 (eq:norms), and Lipschitz-bounded core oxygen reaction F(v) = 1_{Omega_1} q(c_* - v) (eq:F, thm:main).

- Verified 3 exact-Q reaction-diffusion interface suites confirming transmission flux balance 1, energy coercivity 3/2 >= 5/4, and Lipschitz core consumption kinetics
- Formalized 20 Init-only Lean 4.36.0 theorems including energy_form_coercive, flux_transmission_jump_zero, and shell_core_partition_sum (ALL_ZERO_BAD)
