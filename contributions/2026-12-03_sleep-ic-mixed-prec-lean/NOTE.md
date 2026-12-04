# A 65 nm Sleep Monitoring IC with Integrated Multi-Modal Neural Interface and Mixed-Precision Deep Learning Accelerator: Constructive Lean 4 Universal mixed-precision bit-budget reduction proving quantizing weights from `bFull` to `bMix < bFull` strictly cuts total bit operations across `1 <= M` multiply-accumulate units (`M * bMix < M * bFull`)

- **Original Paper:** Yuhan Hou, Yaqian Xu, Xinyu Chen, Savanna Blade, He Jia, Andrew Abdel Malak, [arXiv:2612.01100](https://arxiv.org/abs/2612.01100)
- **Date (UTC):** 2026-12-04T07:17:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b3aae5c1325f947`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sleep_ic_mixed_prec.py`](src/verify_sleep_ic_mixed_prec.py), [`lean/SleepIcMixedPrec.lean`](lean/SleepIcMixedPrec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuhan Hou, Yaqian Xu, Xinyu Chen, Savanna Blade, He Jia, Andrew Abdel Malak ([arXiv:2612.01100](https://arxiv.org/abs/2612.01100), *A 65 nm Sleep Monitoring IC with Integrated Multi-Modal Neural Interface and Mixed-Precision Deep Learning Accelerator*) study A 65 nm Sleep Monitoring IC with Integrated Multi-Modal Neural Interface and Mixed-Precision Deep Learning Accelerator.

## Our Verified Contribution

1. **Universal mixed-precision bit-budget reduction proving quantizing weights from `bFull` to `bMix < bFull` strictly cuts total bit operations across `1 <= M` multiply-accumulate units (`M * bMix < M * bFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mixed-Precision Sleep-Monitoring IC Bit-Operation Dominance) (Python `0/0/0`, `6b3aae5c1325f947`):** exact-Q/integer verification.
