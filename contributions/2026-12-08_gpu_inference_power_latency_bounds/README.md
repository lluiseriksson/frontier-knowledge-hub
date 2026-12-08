# Cycle #2160 — Unmeasured GPU Inference Power & KV-Cache ITL Scaling (`arXiv:2612.11374`)

- **Paper:** Mauricio Fadel Argerich, Jonathan Furst, Marta Patino-Martinez, *Estimating the Energy of LLM Inference Services on Unmeasured GPUs*, [`arXiv:2612.11374`](https://arxiv.org/abs/2612.11374) (`cs.DC`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_gpu_inference_power_latency_bounds.py`](./verify_gpu_inference_power_latency_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GpuInferencePowerLatencyBounds.lean`](./lean/GpuInferencePowerLatencyBounds.lean)

## Verified Core Results
1. **Load-Adjusted GPU Power Curve (`eq:load-adjustment`):** Exact rational checks on $\bar P(\lambda) = P_{\text{idle}} + (P_{\text{busy}} - P_{\text{idle}})\, u(\lambda) + (\hat P_{\text{off}} - P_{\text{busy}})\, \frac{\lambda}{\lambda_{\max}}$ endpoint recovery at $\lambda = 0$ and $\lambda = \lambda_{\max}$ (with $u = 1$).
2. **Batch & Context-Length Decode ITL (`eq:decode-step`, `eq:workload-adjustment`):** Exact checks on affine decode latency $\mathrm{ITL}(B, \ell) = \mathrm{ITL}(B) + B(\ell - \ell_{WC})\frac{m_{kv}}{BW_{\text{GPU}}}$ anchor invariance at $\ell = \ell_{WC}$ and $B = B_0$.
