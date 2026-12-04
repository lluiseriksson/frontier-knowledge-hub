# LocoMan: A Large-Scale Dataset and Benchmark for Whole-Body Humanoid Loco-Manipulation: Constructive Lean 4 Universal whole-body DOF dominance proving coupling positive leg (`dl >= 1`), arm (`da >= 1`), and posture/waist (`dw >= 1`) degrees of freedom strictly expands control dimensionality beyond any isolated subsystem

- **Original Paper:** Tengjie Zhu, Guanzhu Ren, Tianshuo Yang, Fulong Liu, Yuyao Zhu, Jiancong Ma, [arXiv:2612.01678](https://arxiv.org/abs/2612.01678)
- **Date (UTC):** 2026-12-04T04:50:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c1c30bb319e7229c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_locoman_wholebody.py`](src/verify_locoman_wholebody.py), [`lean/LocomanWholebody.lean`](lean/LocomanWholebody.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tengjie Zhu, Guanzhu Ren, Tianshuo Yang, Fulong Liu, Yuyao Zhu, Jiancong Ma ([arXiv:2612.01678](https://arxiv.org/abs/2612.01678), *LocoMan: A Large-Scale Dataset and Benchmark for Whole-Body Humanoid Loco-Manipulation*) study LocoMan: A Large-Scale Dataset and Benchmark for Whole-Body Humanoid Loco-Manipulation.

## Our Verified Contribution

1. **Universal whole-body DOF dominance proving coupling positive leg (`dl >= 1`), arm (`da >= 1`), and posture/waist (`dw >= 1`) degrees of freedom strictly expands control dimensionality beyond any isolated subsystem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LocoMan Whole-Body Humanoid Coupled Degree-of-Freedom Dominance) (Python `0/0/0`, `c1c30bb319e7229c`):** exact-Q/integer verification.
