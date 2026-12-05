# IPE: Inverse Physics Engine for Video: Constructive Lean 4 Universal Inverse-Kinematics Acceleration Recovery proving for any ballistic frame triple `x0`, `x1 = x0 + v0`, `x2 = x0 + 2 * v0 + a` in `Int`, exact discrete acceleration is recovered by `x2 - 2 * x1 + x0 = a`

- **Original Paper:** Nuo Chen, Bangya Liu, Jian Zhang, Guandao Yang, Wuyang Chen, Atlas Wang, Leonidas Guibas, Gordon Wetzstein, Zhiwen Fan, [arXiv:2612.06280](https://arxiv.org/abs/2612.06280)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ecdc87d304d3f8c8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ipe_inv_phys.py`](src/verify_ipe_inv_phys.py), [`lean/IpeInvPhys.lean`](lean/IpeInvPhys.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nuo Chen, Bangya Liu, Jian Zhang, Guandao Yang, Wuyang Chen, Atlas Wang, Leonidas Guibas, Gordon Wetzstein, Zhiwen Fan ([arXiv:2612.06280](https://arxiv.org/abs/2612.06280), *IPE: Inverse Physics Engine for Video*) study IPE: Inverse Physics Engine for Video.

## Our Verified Contribution

1. **Universal Inverse-Kinematics Acceleration Recovery proving for any ballistic frame triple `x0`, `x1 = x0 + v0`, `x2 = x0 + 2 * v0 + a` in `Int`, exact discrete acceleration is recovered by `x2 - 2 * x1 + x0 = a` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Inverse Physics Engine (IPE) Exact Second-Difference Acceleration Recovery) (Python `0/0/0`, `ecdc87d304d3f8c8`):** exact-Q/integer verification.
