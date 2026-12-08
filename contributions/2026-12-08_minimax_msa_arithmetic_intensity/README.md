# Cycle #2121 — MiniMax-M4 Attention Arithmetic Intensity & IO Scaling (`arXiv:2612.11484`)

- **Paper:** MiniMax Team, *MiniMax-M4: Scaling Model Intelligence Under Compute Constraints*, [`arXiv:2612.11484`](https://arxiv.org/abs/2612.11484) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_minimax_msa_arithmetic_intensity.py`](./verify_minimax_msa_arithmetic_intensity.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MinimaxMsaArithmeticIntensity.lean`](./lean/MinimaxMsaArithmeticIntensity.lean)

## Verified Core Results
1. **MMA FLOP & Exponent Ratio Conservation (`eq:msa-v2-arithmetic-intensity`, `eq:msa-v2-mma-exp-ratio`):** Exact algebraic checks on $F_{\mathrm{MMA}} = 2 H_q N k B_k d_k + 2 H_q N k B_k d_v = 2 N_{\exp} (d_k + d_v)$ where $N_{\exp} = H_q N k B_k$.
2. **IO Volume & Asymptotic Roofline Bound (`infrastructure.tex`):** Exact check on $\mathrm{IO} = H_q N(s_Q + s_O) + H_{kv} N k B_k s_{\mathrm{KV}}$ under GQA ratio $H_q = G H_{kv}$, confirming FLOP-to-IO ratio bounded cleanly by $2G(d_k + d_v) / s_{\mathrm{KV}}$.
