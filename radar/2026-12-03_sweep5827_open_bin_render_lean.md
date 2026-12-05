# Sweep #5827 — Perceptually-Driven Tuning of the Open Binaural Renderer: Constructive Lean 4 Universal Interaural-Delay Symmetry proving left/right ear delays `(dL, dR)` satisfy `min dL dR + Int.natAbs ((dL : Int) - (dR : Int)) = max dL dR`, with zero interaural time difference iff centered (`dL = dR`) (`arXiv:2612.06005`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Katarzyna Sochaczewska, Tomasz Rudzki, Luca Resti, Jan Skoglund, Felicia Lim, Jani Huoponen, Gavin Kearney ([arXiv:2612.06005](https://arxiv.org/abs/2612.06005))
- **Contribution:** `contributions/2026-12-04_open-bin-render-lean` (#5651)
- **Verification:** Python `0/0/0` (`9a84aebadf216db5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Interaural-Delay Symmetry proving left/right ear delays `(dL, dR)` satisfy `min dL dR + Int.natAbs ((dL : Int) - (dR : Int)) = max dL dR`, with zero interaural time difference iff centered (`dL = dR`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Open Binaural Renderer Interaural Time-Difference Identity) (`0/0/0`):** exact arithmetic audit (`9a84aebadf216db5`).
