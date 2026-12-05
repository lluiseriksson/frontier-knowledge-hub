# Sweep #6186 — Multi-photon absorption and emission between continuum states: Constructive Lean 4 Universal Net-Absorption Energy Shift proving absorbing `nAbs` and emitting `nEm < nAbs` photons of quantum `1 <= hw` strictly elevates photoelectron continuum energy `e0 < e0 + (nAbs - nEm) * hw` with exact shift `(e0 + (nAbs - nEm) * hw) - e0 = (nAbs - nEm) * hw`. (`arXiv:2612.05788`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Yijie Liao, Eva Lindroth ([arXiv:2612.05788](https://arxiv.org/abs/2612.05788))
- **Contribution:** `contributions/2026-12-04_cont-multiphot-lean` (#5973)
- **Verification:** Python `0/0/0` (`5bf9ec3ef5af9869`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Net-Absorption Energy Shift proving absorbing `nAbs` and emitting `nEm < nAbs` photons of quantum `1 <= hw` strictly elevates photoelectron continuum energy `e0 < e0 + (nAbs - nEm) * hw` with exact shift `(e0 + (nAbs - nEm) * hw) - e0 = (nAbs - nEm) * hw`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Continuum-Continuum Multiphoton Energy-Ladder Balance) (`0/0/0`):** exact arithmetic audit (`5bf9ec3ef5af9869`).
