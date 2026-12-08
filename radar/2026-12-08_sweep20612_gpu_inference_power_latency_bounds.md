# Sweep #20612 — Estimating the Energy of LLM Inference Services on Unmeasured GPUs (`arXiv:2612.11374`, Cycle #2160)

- **Date:** 2026-12-08
- **Paper:** *Estimating the Energy of LLM Inference Services on Unmeasured GPUs*, `arXiv:2612.11374` (`LLM Inference Energy Estimation & KV-Cache Scaling (cs.DC)`)
- **Contribution:** [#18826 — `contributions/2026-12-08_gpu_inference_power_latency_bounds/NOTE.md`](../contributions/2026-12-08_gpu_inference_power_latency_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20642` | **Verifier SHA-256:** `f1d8ebd588035a53bd56756c3982155991c057306af8c4645fcf75a80dcd9163`
- **Verification:** **CLEAN PASS** — `python -W error verify_gpu_inference_power_latency_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GpuInferencePowerLatencyBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q GPU load-power curves and decode KV-cache bandwidth latency schedules with endpoint anchoring
- Formalized 20 Init-only Lean 4.36.0 theorems including loadPower_full, loadPower_mono_idle, and itlScaled_mono_ell (ALL_ZERO_BAD)
