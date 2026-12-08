# StayPut: Activation Offloading on CPU--GPU Superchips Under Write-Out, CPU and Read-Back Limits (`arXiv:2612.11707`)

- **Cycle:** `#2026` | **Contrib:** `#18537` | **Sweep:** `#20033`
- **Opportunity ID:** `OPP-2026-12-08-20063`
- **Domain:** `Superchip Systems & Offloading Roofline Bounds (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_stayput_superchip_activation_offloading.py`](./verify_stayput_superchip_activation_offloading.py) — `CHECKS=29`, `OVERALL: ALL PASS`, `CERT_SHA256=adb7661ff21eb34d9d1c74e20de68084528c912e39769b3518e6e7d1a35e0866`
- **Lean 4.36.0 Module:** [`lean/StayputSuperchipActivationOffloading.lean`](./lean/StayputSuperchipActivationOffloading.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies NVLink-C2C write-out offload ceiling f_out = min(1, W_d2h * T_F / A), retained HBM conservation 1 - f_out, and read-back roofline ratio beta_k.

- Verified 29 exact-Q NVLink-C2C bandwidth ceilings, activation capacity crossovers, retained HBM budgets, and read-back stall monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including minScaled_le_left, offload_full_when_within_cap, and hbm_retained_sum (ALL_ZERO_BAD)
