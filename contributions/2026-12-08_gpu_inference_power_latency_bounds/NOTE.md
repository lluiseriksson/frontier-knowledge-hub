# Estimating the Energy of LLM Inference Services on Unmeasured GPUs (`arXiv:2612.11374`)

- **Cycle:** `#2160` | **Contrib:** `#18826` | **Sweep:** `#20612`
- **Opportunity ID:** `OPP-2026-12-08-20642`
- **Domain:** `LLM Inference Energy Estimation & KV-Cache Scaling (cs.DC)`
- **Python Verifier (`-W error`):** [`verify_gpu_inference_power_latency_bounds.py`](./verify_gpu_inference_power_latency_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=f1d8ebd588035a53bd56756c3982155991c057306af8c4645fcf75a80dcd9163`
- **Lean 4.36.0 Module:** [`lean/GpuInferencePowerLatencyBounds.lean`](./lean/GpuInferencePowerLatencyBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies load-adjusted GPU power interpolation within [P_idle, P_off] and affine KV-cache inter-token latency scaling ITL(B, ell).

- Verified 3 exact-Q GPU load-power curves and decode KV-cache bandwidth latency schedules with endpoint anchoring
- Formalized 20 Init-only Lean 4.36.0 theorems including loadPower_full, loadPower_mono_idle, and itlScaled_mono_ell (ALL_ZERO_BAD)
