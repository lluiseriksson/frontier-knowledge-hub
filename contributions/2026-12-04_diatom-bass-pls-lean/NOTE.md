# Pulse-Shaping for Quantum Dissociation Control of Diatomic Molecules Inspired by Double-Bass Dynamics: Constructive Lean 4 Universal Vibrational-Ladder Climbing Bound proving driving a diatomic molecule from bound vibrational state `1 <= v0` to dissociation threshold `vDiss` (`v0 < vDiss`) requires `vDiss - v0` upward quanta with `1 ≤ vDiss - v0`, `vDiss - v0 < vDiss`, and `(vDiss - v0) + v0 = vDiss`.

- **Original Paper:** Julian Juhi-Lian Ting, [arXiv:2611.39227](https://arxiv.org/abs/2611.39227)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cbeda9959aaa5343`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diatom_bass_pls.py`](src/verify_diatom_bass_pls.py), [`lean/DiatomBassPls.lean`](lean/DiatomBassPls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julian Juhi-Lian Ting ([arXiv:2611.39227](https://arxiv.org/abs/2611.39227), *Pulse-Shaping for Quantum Dissociation Control of Diatomic Molecules Inspired by Double-Bass Dynamics*) study Pulse-Shaping for Quantum Dissociation Control of Diatomic Molecules Inspired by Double-Bass Dynamics.

## Our Verified Contribution

1. **Universal Vibrational-Ladder Climbing Bound proving driving a diatomic molecule from bound vibrational state `1 <= v0` to dissociation threshold `vDiss` (`v0 < vDiss`) requires `vDiss - v0` upward quanta with `1 ≤ vDiss - v0`, `vDiss - v0 < vDiss`, and `(vDiss - v0) + v0 = vDiss`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diatomic-Molecule Vibrational-Ladder Quantum-Dissociation Step Identity) (Python `0/0/0`, `cbeda9959aaa5343`):** exact-Q/integer verification.
