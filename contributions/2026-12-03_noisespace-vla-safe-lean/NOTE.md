# Noise-Space Safety Corrector for Vision-Language-Action Models: Constructive Lean 4 Universal safety-barrier margin theorem proving that if nominal action clearance `m >= delta` under Lipschitz noise perturbation `delta`, the corrected action remains strictly inside the safe set (`m - delta >= 0`)

- **Original Paper:** Dohyun Kim, Kyungyoon Jung, Hyeongyu Kang, Taeyoung Yun, Jaewoo Lee, Jeongmin Park, [arXiv:2612.03665](https://arxiv.org/abs/2612.03665)
- **Date (UTC):** 2026-12-04T02:34:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9cf8ad1811b7e12b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_noisespace_vla_safe.py`](src/verify_noisespace_vla_safe.py), [`lean/NoisespaceVlaSafe.lean`](lean/NoisespaceVlaSafe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dohyun Kim, Kyungyoon Jung, Hyeongyu Kang, Taeyoung Yun, Jaewoo Lee, Jeongmin Park ([arXiv:2612.03665](https://arxiv.org/abs/2612.03665), *Noise-Space Safety Corrector for Vision-Language-Action Models*) study Noise-Space Safety Corrector for Vision-Language-Action Models.

## Our Verified Contribution

1. **Universal safety-barrier margin theorem proving that if nominal action clearance `m >= delta` under Lipschitz noise perturbation `delta`, the corrected action remains strictly inside the safe set (`m - delta >= 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Noise-Space VLA Safety Corrector Barrier Margin Preservation) (Python `0/0/0`, `9cf8ad1811b7e12b`):** exact-Q/integer verification.
