# LeanHardware: Bringing Formal Assurance to Vibe Hardware Development from Intent to RTL via Lean 4: Constructive Lean 4 Universal Gate-Level Full-Adder Correctness proving that for all Boolean RTL inputs `a b cin : Bool`, gate-level `sumBit = xor (xor a b) cin` and `coutBit = (a && b) || (cin && xor a b)` exactly satisfy arithmetic specification `b2n a + b2n b + b2n cin = 2 * b2n coutBit + b2n sumBit` (zero axioms!)

- **Original Paper:** Wenji Fang, Ziyi Yang, Peichen Xie, Xian Zhang, Ruize Tang, Tianyu Chen, Fan Yang, Jing Wang, Yao Lu, Mengming Li, Wenkai Li, Zhiyuan Yan, Hongce Zhang, Zhiyao Xie, [arXiv:2612.05355](https://arxiv.org/abs/2612.05355)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f0dd66b402c4427a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_leanhardware_rtl.py`](src/verify_leanhardware_rtl.py), [`lean/LeanhardwareRtl.lean`](lean/LeanhardwareRtl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wenji Fang, Ziyi Yang, Peichen Xie, Xian Zhang, Ruize Tang, Tianyu Chen, Fan Yang, Jing Wang, Yao Lu, Mengming Li, Wenkai Li, Zhiyuan Yan, Hongce Zhang, Zhiyao Xie ([arXiv:2612.05355](https://arxiv.org/abs/2612.05355), *LeanHardware: Bringing Formal Assurance to Vibe Hardware Development from Intent to RTL via Lean 4*) study LeanHardware: Bringing Formal Assurance to Vibe Hardware Development from Intent to RTL via Lean 4.

## Our Verified Contribution

1. **Universal Gate-Level Full-Adder Correctness proving that for all Boolean RTL inputs `a b cin : Bool`, gate-level `sumBit = xor (xor a b) cin` and `coutBit = (a && b) || (cin && xor a b)` exactly satisfy arithmetic specification `b2n a + b2n b + b2n cin = 2 * b2n coutBit + b2n sumBit` (zero axioms!) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LeanHardware Intent-to-RTL Verified 1-Bit Full-Adder Specification Equivalence) (Python `0/0/0`, `f0dd66b402c4427a`):** exact-Q/integer verification.
