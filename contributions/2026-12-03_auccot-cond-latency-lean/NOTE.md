# AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models: Constructive Lean 4 Universal conditional-CoT compute savings proving invoking CoT overhead `c_cot` only on `k <= T` high-uncertainty steps saves exactly `(T - k) * c_cot` relative to unconditional CoT

- **Original Paper:** Sehee Kweon, Wooyul Jung, Geunhee Kim, Donghwa Kang, Jiwon Mun, Byoung-Tak Zhang, [arXiv:2612.03209](https://arxiv.org/abs/2612.03209)
- **Date (UTC):** 2026-12-04T02:34:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`62e3a20e3c4f28e1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_auccot_cond_latency.py`](src/verify_auccot_cond_latency.py), [`lean/AuccotCondLatency.lean`](lean/AuccotCondLatency.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sehee Kweon, Wooyul Jung, Geunhee Kim, Donghwa Kang, Jiwon Mun, Byoung-Tak Zhang ([arXiv:2612.03209](https://arxiv.org/abs/2612.03209), *AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models*) study AUC-CoT: Action-Uncertainty-Conditioned Chain-of-Thought Reasoning for Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal conditional-CoT compute savings proving invoking CoT overhead `c_cot` only on `k <= T` high-uncertainty steps saves exactly `(T - k) * c_cot` relative to unconditional CoT (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AUC-CoT Action-Uncertainty-Conditioned Reasoning Latency Savings) (Python `0/0/0`, `62e3a20e3c4f28e1`):** exact-Q/integer verification.
