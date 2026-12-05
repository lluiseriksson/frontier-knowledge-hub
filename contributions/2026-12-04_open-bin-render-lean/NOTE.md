# Perceptually-Driven Tuning of the Open Binaural Renderer: Constructive Lean 4 Universal Interaural-Delay Symmetry proving left/right ear delays `(dL, dR)` satisfy `min dL dR + Int.natAbs ((dL : Int) - (dR : Int)) = max dL dR`, with zero interaural time difference iff centered (`dL = dR`)

- **Original Paper:** Katarzyna Sochaczewska, Tomasz Rudzki, Luca Resti, Jan Skoglund, Felicia Lim, Jani Huoponen, Gavin Kearney, [arXiv:2612.06005](https://arxiv.org/abs/2612.06005)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9a84aebadf216db5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_open_bin_render.py`](src/verify_open_bin_render.py), [`lean/OpenBinRender.lean`](lean/OpenBinRender.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Katarzyna Sochaczewska, Tomasz Rudzki, Luca Resti, Jan Skoglund, Felicia Lim, Jani Huoponen, Gavin Kearney ([arXiv:2612.06005](https://arxiv.org/abs/2612.06005), *Perceptually-Driven Tuning of the Open Binaural Renderer*) study Perceptually-Driven Tuning of the Open Binaural Renderer.

## Our Verified Contribution

1. **Universal Interaural-Delay Symmetry proving left/right ear delays `(dL, dR)` satisfy `min dL dR + Int.natAbs ((dL : Int) - (dR : Int)) = max dL dR`, with zero interaural time difference iff centered (`dL = dR`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Open Binaural Renderer Interaural Time-Difference Identity) (Python `0/0/0`, `9a84aebadf216db5`):** exact-Q/integer verification.
