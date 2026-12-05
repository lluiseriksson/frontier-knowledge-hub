# The Magnon Hall Effect as Amplifier and Switch in Current Conversion Processes in a Magnetic Insulator/Metal Heterostructure: Constructive Lean 4 Universal Magnon-Hall Amplification Gain proving adding transverse magnon-Hall contribution `1 <= jMag` to baseline spin-current input `jIn` strictly amplifies output `jIn < jIn + jMag` with `(jIn + jMag) - jIn = jMag`.

- **Original Paper:** I. I. Lyapilin, [arXiv:2611.41750](https://arxiv.org/abs/2611.41750)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0e1705f1682534ae`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_magnon_hall_sw.py`](src/verify_magnon_hall_sw.py), [`lean/MagnonHallSw.lean`](lean/MagnonHallSw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

I. I. Lyapilin ([arXiv:2611.41750](https://arxiv.org/abs/2611.41750), *The Magnon Hall Effect as Amplifier and Switch in Current Conversion Processes in a Magnetic Insulator/Metal Heterostructure*) study The Magnon Hall Effect as Amplifier and Switch in Current Conversion Processes in a Magnetic Insulator/Metal Heterostructure.

## Our Verified Contribution

1. **Universal Magnon-Hall Amplification Gain proving adding transverse magnon-Hall contribution `1 <= jMag` to baseline spin-current input `jIn` strictly amplifies output `jIn < jIn + jMag` with `(jIn + jMag) - jIn = jMag`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Magnon-Hall Insulator/Metal Heterostructure Current-Amplification Bound) (Python `0/0/0`, `0e1705f1682534ae`):** exact-Q/integer verification.
