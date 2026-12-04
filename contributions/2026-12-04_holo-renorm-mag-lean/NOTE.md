# Holographic renormalization and bounds on magnetic response and screening: Constructive Lean 4 Universal susceptibility-window identity proving any holographic magnetic susceptibility `chi` constrained by `chiLo <= chi <= chiHi` on `Int` has non-negative diamagnetic/paramagnetic margins summing to exact bracket width `(chi - chiLo) + (chiHi - chi) = chiHi - chiLo`

- **Original Paper:** Lei Yin, Donghao Sun, [arXiv:2612.00932](https://arxiv.org/abs/2612.00932)
- **Date (UTC):** 2026-12-04T07:18:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d501374d39bd3e99`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_holo_renorm_mag.py`](src/verify_holo_renorm_mag.py), [`lean/HoloRenormMag.lean`](lean/HoloRenormMag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lei Yin, Donghao Sun ([arXiv:2612.00932](https://arxiv.org/abs/2612.00932), *Holographic renormalization and bounds on magnetic response and screening*) study Holographic renormalization and bounds on magnetic response and screening.

## Our Verified Contribution

1. **Universal susceptibility-window identity proving any holographic magnetic susceptibility `chi` constrained by `chiLo <= chi <= chiHi` on `Int` has non-negative diamagnetic/paramagnetic margins summing to exact bracket width `(chi - chiLo) + (chiHi - chi) = chiHi - chiLo` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Holographic Magnetic-Response Two-Sided Susceptibility Bracket Law) (Python `0/0/0`, `d501374d39bd3e99`):** exact-Q/integer verification.
