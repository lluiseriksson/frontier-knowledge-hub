# Cycle #2020 — Parallel Instance Decoding Depth, F1 Harmonic Bound & Throughput Identities (`arXiv:2612.11701`)

- **Paper:** Shubham Patle, Muhammad Zaigham Zaheer, Mustansar Fiaz, Hanoona Abdul Rasheed, Fahad Shahbaz Khan, Salman Khan, *Parallel Instance Decoding for Language-Guided Localization in Aerial Images*, [`arXiv:2612.11701`](https://arxiv.org/abs/2612.11701) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_pid_parallel_instance_decoding.py`](./verify_pid_parallel_instance_decoding.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PidParallelInstanceDecoding.lean`](./lean/PidParallelInstanceDecoding.lean)

## Verified Core Results
1. **Sequential vs. Parallel Decoding Depth (`eq:depth`, `eq:factorization`):** Exact integer/rational verification that direct autoregressive decoding depth $D_{\mathrm{direct}} = \sum_{c=1}^C n_c s_{\mathrm{box}} = N s_{\mathrm{box}}$ bounds parallel grouped instance decoding depth $D_{\mathrm{PID}} = \max_c (n_c + 1) + \mathbf{1}[N > 0]$ whenever $s_{\mathrm{box}} \ge 2$ or $C \ge 2$.
2. **Balanced Loss Normalization & Grounding Metrics (`eq:pid-appendix-normalization`, `eq:grounding-metrics`, `eq:efficiency-throughput`):** Exact rational verification of $\mathrm{F1}_\tau = \frac{2\bar P_\tau \bar R_\tau}{\bar P_\tau + \bar R_\tau} \le \frac{\bar P_\tau + \bar R_\tau}{2}$, Markov inequality $\tau \cdot \mathrm{Acc}@\tau \le \mathrm{mIoU}$, and throughput identity $\mathrm{TPI} \cdot \mathrm{BPS} = \frac{1}{M}\sum_i B_i$.
