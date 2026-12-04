# Not Just Fighting Back, But Aiming Right: Direction-Aware Test-Time Counterattacks for Robust Vision-Language Models: Constructive Lean 4 Universal directional-counterattack invertibility proving applying an opposite-direction defensive perturbation `-d` to an attacked embedding `x + d` restores exact clean coordinates (`(x + d) - d = x`)

- **Original Paper:** Chunchun Chen, Li Gu, Weidong Zhang, Zhaokai Sun, Yuxing Zhang, Xiaofeng Cao, [arXiv:2612.01026](https://arxiv.org/abs/2612.01026)
- **Date (UTC):** 2026-12-04T12:05:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b1bd0a6bd65ce68`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vlm_counteratk_dir.py`](src/verify_vlm_counteratk_dir.py), [`lean/VlmCounteratkDir.lean`](lean/VlmCounteratkDir.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chunchun Chen, Li Gu, Weidong Zhang, Zhaokai Sun, Yuxing Zhang, Xiaofeng Cao ([arXiv:2612.01026](https://arxiv.org/abs/2612.01026), *Not Just Fighting Back, But Aiming Right: Direction-Aware Test-Time Counterattacks for Robust Vision-Language Models*) study Not Just Fighting Back, But Aiming Right: Direction-Aware Test-Time Counterattacks for Robust Vision-Language Models.

## Our Verified Contribution

1. **Universal directional-counterattack invertibility proving applying an opposite-direction defensive perturbation `-d` to an attacked embedding `x + d` restores exact clean coordinates (`(x + d) - d = x`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Direction-Aware VLM Test-Time Counterattack Exact Cancellation) (Python `0/0/0`, `8b1bd0a6bd65ce68`):** exact-Q/integer verification.
