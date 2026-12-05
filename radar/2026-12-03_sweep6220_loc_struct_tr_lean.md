# Sweep #6220 — Overcoming the tradeoff between time-resolution and reliability in local structure determination: Constructive Lean 4 Universal Acquisition-Resolution Gain proving shorter reliable PDF exposure `dtFast < dtSlow` over `1 <= nFrames` frames strictly cuts total experiment time `nFrames * dtFast < nFrames * dtSlow` by exact saving `nFrames * (dtSlow - dtFast)`. (`arXiv:2612.05344`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Rana Hossain, Koji Ohara, Koki Muraoka, Satoshi Hiroi, Maxence Vigier, Michael J. Pitcher, Akira Miura ([arXiv:2612.05344](https://arxiv.org/abs/2612.05344))
- **Contribution:** `contributions/2026-12-04_loc-struct-tr-lean` (#6007)
- **Verification:** Python `0/0/0` (`83e763c953b7e1b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Acquisition-Resolution Gain proving shorter reliable PDF exposure `dtFast < dtSlow` over `1 <= nFrames` frames strictly cuts total experiment time `nFrames * dtFast < nFrames * dtSlow` by exact saving `nFrames * (dtSlow - dtFast)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Local-Structure Time-Resolution Frame-Count Gain Identity) (`0/0/0`):** exact arithmetic audit (`83e763c953b7e1b0`).
