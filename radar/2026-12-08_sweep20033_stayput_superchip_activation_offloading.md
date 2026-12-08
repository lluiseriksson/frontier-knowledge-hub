# Sweep #20033 — StayPut: Activation Offloading on CPU--GPU Superchips Under Write-Out, CPU and Read-Back Limits (`arXiv:2612.11707`, Cycle #2026)

- **Date:** 2026-12-08
- **Paper:** *StayPut: Activation Offloading on CPU--GPU Superchips Under Write-Out, CPU and Read-Back Limits*, `arXiv:2612.11707` (`Superchip Systems & Offloading Roofline Bounds (cs.DC)`)
- **Contribution:** [#18537 — `contributions/2026-12-08_stayput_superchip_activation_offloading/NOTE.md`](../contributions/2026-12-08_stayput_superchip_activation_offloading/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20063` | **Verifier SHA-256:** `adb7661ff21eb34d9d1c74e20de68084528c912e39769b3518e6e7d1a35e0866`
- **Verification:** **CLEAN PASS** — `python -W error verify_stayput_superchip_activation_offloading.py` -> `CHECKS=29`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StayputSuperchipActivationOffloading.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 29 exact-Q NVLink-C2C bandwidth ceilings, activation capacity crossovers, retained HBM budgets, and read-back stall monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems including minScaled_le_left, offload_full_when_within_cap, and hbm_retained_sum (ALL_ZERO_BAD)
