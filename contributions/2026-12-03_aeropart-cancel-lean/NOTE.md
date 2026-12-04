# AeroPartBench: Error Dilution and Cancellation in the Evaluation of Neural Aerodynamics: Constructive Lean 4 Universal force-integration cancellation theorem (`e : Int`, `0 < e`)

- **Original Paper:** Peiyu Zang, Chenheng Xu, Yixin Zhu, [arXiv:2612.04313](https://arxiv.org/abs/2612.04313)
- **Date (UTC):** 2026-12-04T02:33:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2203275b99deaca8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aeropart_cancel.py`](src/verify_aeropart_cancel.py), [`lean/AeropartCancel.lean`](lean/AeropartCancel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peiyu Zang, Chenheng Xu, Yixin Zhu ([arXiv:2612.04313](https://arxiv.org/abs/2612.04313), *AeroPartBench: Error Dilution and Cancellation in the Evaluation of Neural Aerodynamics*) study AeroPartBench: Error Dilution and Cancellation in the Evaluation of Neural Aerodynamics.

## Our Verified Contribution

1. **Universal force-integration cancellation theorem (`e : Int`, `0 < e`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`AeroPartBench` Neural Aerodynamics: Exact Error-Cancellation Paradox) (Python `0/0/0`, `2203275b99deaca8`):** exact-Q/integer verification.
