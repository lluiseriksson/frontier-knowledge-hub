# Sweep #6261 — Benchmarking DT-ARPES: A Data Analysis Tool for Time- and Angle-Resolved Photoemission Spectroscopy: Constructive Lean 4 Universal 3D tr-ARPES Datacube Size proving positive pump-probe delay `1 <= nt`, kinetic-energy `1 <= ne`, and momentum `1 <= nk` axes yield strictly positive tensor volume `1 <= nt * ne * nk` obeying associative indexing `(nt * ne) * nk = nt * (ne * nk)`. (`arXiv:2612.04600`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Iftakhar Bin Elius, Nathan Valadez, Abul K. Azad, Henry Kapteyn, Madhab Neupane, Filip Ronning, Antoinette J Taylor, Margaret Murnane, Tika R. Kafle ([arXiv:2612.04600](https://arxiv.org/abs/2612.04600))
- **Contribution:** `contributions/2026-12-04_dtarpes-bench-lean` (#6048)
- **Verification:** Python `0/0/0` (`a1191a8942e7e9f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 3D tr-ARPES Datacube Size proving positive pump-probe delay `1 <= nt`, kinetic-energy `1 <= ne`, and momentum `1 <= nk` axes yield strictly positive tensor volume `1 <= nt * ne * nk` obeying associative indexing `(nt * ne) * nk = nt * (ne * nk)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DT-ARPES Pump-Probe (Delay x Energy x Momentum) Datacube Cardinality) (`0/0/0`):** exact arithmetic audit (`a1191a8942e7e9f5`).
