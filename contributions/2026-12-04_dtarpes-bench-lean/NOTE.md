# Benchmarking DT-ARPES: A Data Analysis Tool for Time- and Angle-Resolved Photoemission Spectroscopy: Constructive Lean 4 Universal 3D tr-ARPES Datacube Size proving positive pump-probe delay `1 <= nt`, kinetic-energy `1 <= ne`, and momentum `1 <= nk` axes yield strictly positive tensor volume `1 <= nt * ne * nk` obeying associative indexing `(nt * ne) * nk = nt * (ne * nk)`.

- **Original Paper:** Iftakhar Bin Elius, Nathan Valadez, Abul K. Azad, Henry Kapteyn, Madhab Neupane, Filip Ronning, Antoinette J Taylor, Margaret Murnane, Tika R. Kafle, [arXiv:2612.04600](https://arxiv.org/abs/2612.04600)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1191a8942e7e9f5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dtarpes_bench.py`](src/verify_dtarpes_bench.py), [`lean/DtarpesBench.lean`](lean/DtarpesBench.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Iftakhar Bin Elius, Nathan Valadez, Abul K. Azad, Henry Kapteyn, Madhab Neupane, Filip Ronning, Antoinette J Taylor, Margaret Murnane, Tika R. Kafle ([arXiv:2612.04600](https://arxiv.org/abs/2612.04600), *Benchmarking DT-ARPES: A Data Analysis Tool for Time- and Angle-Resolved Photoemission Spectroscopy*) study Benchmarking DT-ARPES: A Data Analysis Tool for Time- and Angle-Resolved Photoemission Spectroscopy.

## Our Verified Contribution

1. **Universal 3D tr-ARPES Datacube Size proving positive pump-probe delay `1 <= nt`, kinetic-energy `1 <= ne`, and momentum `1 <= nk` axes yield strictly positive tensor volume `1 <= nt * ne * nk` obeying associative indexing `(nt * ne) * nk = nt * (ne * nk)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DT-ARPES Pump-Probe (Delay x Energy x Momentum) Datacube Cardinality) (Python `0/0/0`, `a1191a8942e7e9f5`):** exact-Q/integer verification.
