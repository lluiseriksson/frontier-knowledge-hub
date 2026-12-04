# Sweep #3281 — Too Many Digits? A Test of False Precision in Language-Model Calculations: Constructive Lean 4 Universal false-precision criterion proving reporting `dRep > dSig` digits beyond measurement-justified significant figures produces `1 <= dRep - dSig` spurious digits (`dSig + (dRep - dSig) = dRep`) (`arXiv:2612.02818`)

- **Date (UTC):** 2026-12-04T04:51:36Z
- **Original author(s):** Abdullah Al Mamun, Justin Zhan ([arXiv:2612.02818](https://arxiv.org/abs/2612.02818))
- **Contribution:** `contributions/2026-12-03_false-prec-4860-lean` (#3190)
- **Verification:** Python `0/0/0` (`8aadd8fca59764df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal false-precision criterion proving reporting `dRep > dSig` digits beyond measurement-justified significant figures produces `1 <= dRep - dSig` spurious digits (`dSig + (dRep - dSig) = dRep`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (False-Precision Significant-Figure Excess & 4,860-Response Grid Conservation) (`0/0/0`):** exact arithmetic audit (`8aadd8fca59764df`).
