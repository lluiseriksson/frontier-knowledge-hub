# Cycle #2026 — StayPut CPU–GPU Superchip Offload Fraction & Roofline Stall Ratio (`arXiv:2612.11707`)

- **Paper:** Xun Zhou, Zhufan Gu, Hui Feng, *StayPut: Activation Offloading on CPU--GPU Superchips Under Write-Out, CPU and Read-Back Limits*, [`arXiv:2612.11707`](https://arxiv.org/abs/2612.11707) (`cs.DC`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_stayput_superchip_activation_offloading.py`](./verify_stayput_superchip_activation_offloading.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/StayputSuperchipActivationOffloading.lean`](./lean/StayputSuperchipActivationOffloading.lean)

## Verified Core Results
1. **Write-Out Bandwidth Offload Ceiling (`eq:fout`):** Exact rational checks on $f_{\mathrm{out}} = \min\!\left(1, \frac{W_{\mathrm{d2h}} T_F}{A}\right)$, confirming $f_{\mathrm{out}} \in [0, 1]$, full overlap $f_{\mathrm{out}} = 1$ iff write-out volume $A \le W_{\mathrm{d2h}} T_F$, and exact retained HBM fraction $1 - f_{\mathrm{out}}$.
2. **Read-Back Stall Roofline Ratio (`eq:beta`):** Exact rational verification of $\beta_k = \frac{\eta_k P_{\mathrm{peak}}}{W_{\mathrm{h2d}}}$, monotonicity in compute efficiency $\eta_k$ and peak FLOP/s $P_{\mathrm{peak}}$, and effective pipeline step latency under bounded NVLink-C2C bandwidth $W_{\mathrm{h2d}}$.
