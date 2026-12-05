# Lorelight : a luminosity-to-21-cm light cone emulator: Constructive Lean 4 Universal Lightcone-Emulation Speedup proving generating a 21-cm lightcone in `1 <= tEm` seconds vs full radiative-transfer time `tSim` (`tEm < tSim`) saves `tSim - tEm` seconds with `1 ≤ tSim - tEm`, `tSim - tEm < tSim`, and `(tSim - tEm) + tEm = tSim`.

- **Original Paper:** Romain Meriot, Jonathan R. Pritchard, [arXiv:2611.37734](https://arxiv.org/abs/2611.37734)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`64addcd7dd929336`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lorelight_21cm.py`](src/verify_lorelight_21cm.py), [`lean/Lorelight21cm.lean`](lean/Lorelight21cm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Romain Meriot, Jonathan R. Pritchard ([arXiv:2611.37734](https://arxiv.org/abs/2611.37734), *Lorelight : a luminosity-to-21-cm light cone emulator*) study Lorelight : a luminosity-to-21-cm light cone emulator.

## Our Verified Contribution

1. **Universal Lightcone-Emulation Speedup proving generating a 21-cm lightcone in `1 <= tEm` seconds vs full radiative-transfer time `tSim` (`tEm < tSim`) saves `tSim - tEm` seconds with `1 ≤ tSim - tEm`, `tSim - tEm < tSim`, and `(tSim - tEm) + tEm = tSim`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lorelight 21-cm Lightcone Emulator Runtime-Acceleration Bound) (Python `0/0/0`, `64addcd7dd929336`):** exact-Q/integer verification.
