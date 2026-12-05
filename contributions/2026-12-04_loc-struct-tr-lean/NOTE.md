# Overcoming the tradeoff between time-resolution and reliability in local structure determination: Constructive Lean 4 Universal Acquisition-Resolution Gain proving shorter reliable PDF exposure `dtFast < dtSlow` over `1 <= nFrames` frames strictly cuts total experiment time `nFrames * dtFast < nFrames * dtSlow` by exact saving `nFrames * (dtSlow - dtFast)`.

- **Original Paper:** Rana Hossain, Koji Ohara, Koki Muraoka, Satoshi Hiroi, Maxence Vigier, Michael J. Pitcher, Akira Miura, [arXiv:2612.05344](https://arxiv.org/abs/2612.05344)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`83e763c953b7e1b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loc_struct_tr.py`](src/verify_loc_struct_tr.py), [`lean/LocStructTr.lean`](lean/LocStructTr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rana Hossain, Koji Ohara, Koki Muraoka, Satoshi Hiroi, Maxence Vigier, Michael J. Pitcher, Akira Miura ([arXiv:2612.05344](https://arxiv.org/abs/2612.05344), *Overcoming the tradeoff between time-resolution and reliability in local structure determination*) study Overcoming the tradeoff between time-resolution and reliability in local structure determination.

## Our Verified Contribution

1. **Universal Acquisition-Resolution Gain proving shorter reliable PDF exposure `dtFast < dtSlow` over `1 <= nFrames` frames strictly cuts total experiment time `nFrames * dtFast < nFrames * dtSlow` by exact saving `nFrames * (dtSlow - dtFast)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Local-Structure Time-Resolution Frame-Count Gain Identity) (Python `0/0/0`, `83e763c953b7e1b0`):** exact-Q/integer verification.
