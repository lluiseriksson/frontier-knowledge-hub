# Topologically compensated polar skyrmions in twisted oxide membranes: Constructive Lean 4 Universal Skyrmion-Antiskyrmion Compensation proving equal counts `1 <= qPos` of `+1` skyrmions and `qNeg = qPos` of `-1` compensating textures (`qPos + qNeg = qTot`) yield zero net topological charge with `qPos < qTot` and `qTot - qPos = qNeg`.

- **Original Paper:** Young-Hoon Kim, Harrison A. Walker, Haozhi Sha et al., [arXiv:2611.36781](https://arxiv.org/abs/2611.36781)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28a92ae928463b7d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_twist_ox_skyrm.py`](src/verify_twist_ox_skyrm.py), [`lean/TwistOxSkyrm.lean`](lean/TwistOxSkyrm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Young-Hoon Kim, Harrison A. Walker, Haozhi Sha et al. ([arXiv:2611.36781](https://arxiv.org/abs/2611.36781), *Topologically compensated polar skyrmions in twisted oxide membranes*) study Topologically compensated polar skyrmions in twisted oxide membranes.

## Our Verified Contribution

1. **Universal Skyrmion-Antiskyrmion Compensation proving equal counts `1 <= qPos` of `+1` skyrmions and `qNeg = qPos` of `-1` compensating textures (`qPos + qNeg = qTot`) yield zero net topological charge with `qPos < qTot` and `qTot - qPos = qNeg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Twisted Oxide-Membrane Topologically Compensated Polar-Skyrmion Charge Balance) (Python `0/0/0`, `28a92ae928463b7d`):** exact-Q/integer verification.
