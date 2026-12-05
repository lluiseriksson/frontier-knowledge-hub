# Multi-photon absorption and emission between continuum states: Constructive Lean 4 Universal Net-Absorption Energy Shift proving absorbing `nAbs` and emitting `nEm < nAbs` photons of quantum `1 <= hw` strictly elevates photoelectron continuum energy `e0 < e0 + (nAbs - nEm) * hw` with exact shift `(e0 + (nAbs - nEm) * hw) - e0 = (nAbs - nEm) * hw`.

- **Original Paper:** Yijie Liao, Eva Lindroth, [arXiv:2612.05788](https://arxiv.org/abs/2612.05788)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5bf9ec3ef5af9869`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cont_multiphot.py`](src/verify_cont_multiphot.py), [`lean/ContMultiphot.lean`](lean/ContMultiphot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yijie Liao, Eva Lindroth ([arXiv:2612.05788](https://arxiv.org/abs/2612.05788), *Multi-photon absorption and emission between continuum states*) study Multi-photon absorption and emission between continuum states.

## Our Verified Contribution

1. **Universal Net-Absorption Energy Shift proving absorbing `nAbs` and emitting `nEm < nAbs` photons of quantum `1 <= hw` strictly elevates photoelectron continuum energy `e0 < e0 + (nAbs - nEm) * hw` with exact shift `(e0 + (nAbs - nEm) * hw) - e0 = (nAbs - nEm) * hw`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Continuum-Continuum Multiphoton Energy-Ladder Balance) (Python `0/0/0`, `5bf9ec3ef5af9869`):** exact-Q/integer verification.
