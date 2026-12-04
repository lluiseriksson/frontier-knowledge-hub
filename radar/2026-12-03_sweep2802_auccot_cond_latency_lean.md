# Sweep #2802 — AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models: Constructive Lean 4 Universal conditional-CoT compute savings proving invoking CoT overhead `c_cot` only on `k <= T` high-uncertainty steps saves exactly `(T - k) * c_cot` relative to unconditional CoT (`arXiv:2612.03209`)

- **Date (UTC):** 2026-12-04T02:34:49Z
- **Original author(s):** Sehee Kweon, Wooyul Jung, Geunhee Kim, Donghwa Kang, Jiwon Mun, Byoung-Tak Zhang ([arXiv:2612.03209](https://arxiv.org/abs/2612.03209))
- **Contribution:** `contributions/2026-12-03_auccot-cond-latency-lean` (#2727)
- **Verification:** Python `0/0/0` (`62e3a20e3c4f28e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal conditional-CoT compute savings proving invoking CoT overhead `c_cot` only on `k <= T` high-uncertainty steps saves exactly `(T - k) * c_cot` relative to unconditional CoT (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AUC-CoT Action-Uncertainty-Conditioned Reasoning Latency Savings) (`0/0/0`):** exact arithmetic audit (`62e3a20e3c4f28e1`).
