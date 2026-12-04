# An Open-Source CMOS ASIC for I/Q Based Electrode-Skin Impedance Mismatch Extraction: Constructive Lean 4 Universal Differential-Impedance Mismatch Law proving differential mismatch `Int.natAbs (z1 - z2)` is symmetric and vanishes if and only if electrode impedances match (`z1 = z2`)

- **Original Paper:** Imasha Nethmal, Lohan Atapattu, Erandee Jayathilaka, Sajitha Madugalle, Avishka Herath, Kithmin Wickremasinghe, Simon L. Kappel, Nilan Udayanga, Chamira U. S. Edussooriya, [arXiv:2612.05793](https://arxiv.org/abs/2612.05793)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`babfdcb3a76e611a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cmos_iq_imped.py`](src/verify_cmos_iq_imped.py), [`lean/CmosIqImped.lean`](lean/CmosIqImped.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Imasha Nethmal, Lohan Atapattu, Erandee Jayathilaka, Sajitha Madugalle, Avishka Herath, Kithmin Wickremasinghe, Simon L. Kappel, Nilan Udayanga, Chamira U. S. Edussooriya ([arXiv:2612.05793](https://arxiv.org/abs/2612.05793), *An Open-Source CMOS ASIC for I/Q Based Electrode-Skin Impedance Mismatch Extraction*) study An Open-Source CMOS ASIC for I/Q Based Electrode-Skin Impedance Mismatch Extraction.

## Our Verified Contribution

1. **Universal Differential-Impedance Mismatch Law proving differential mismatch `Int.natAbs (z1 - z2)` is symmetric and vanishes if and only if electrode impedances match (`z1 = z2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CMOS I/Q Electrode-Skin Impedance Mismatch Symmetry & Zero Law) (Python `0/0/0`, `babfdcb3a76e611a`):** exact-Q/integer verification.
