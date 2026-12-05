# Sweep #7130 — Lorelight : a luminosity-to-21-cm light cone emulator: Constructive Lean 4 Universal Lightcone-Emulation Speedup proving generating a 21-cm lightcone in `1 <= tEm` seconds vs full radiative-transfer time `tSim` (`tEm < tSim`) saves `tSim - tEm` seconds with `1 ≤ tSim - tEm`, `tSim - tEm < tSim`, and `(tSim - tEm) + tEm = tSim`. (`arXiv:2611.37734`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Romain Meriot, Jonathan R. Pritchard ([arXiv:2611.37734](https://arxiv.org/abs/2611.37734))
- **Contribution:** `contributions/2026-12-04_lorelight-21cm-lean` (#6868)
- **Verification:** Python `0/0/0` (`64addcd7dd929336`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Lightcone-Emulation Speedup proving generating a 21-cm lightcone in `1 <= tEm` seconds vs full radiative-transfer time `tSim` (`tEm < tSim`) saves `tSim - tEm` seconds with `1 ≤ tSim - tEm`, `tSim - tEm < tSim`, and `(tSim - tEm) + tEm = tSim`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Lorelight 21-cm Lightcone Emulator Runtime-Acceleration Bound) (`0/0/0`):** exact arithmetic audit (`64addcd7dd929336`).
