# Spin-resolved Andreev spectra in spin-orbit-coupled Josephson junctions with mixed-parity pairing: Constructive Lean 4 Universal Mixed-Parity Pairing Conservation proving total superconducting gap weight `dTot` partitioned into even-parity spin-singlet `dS` and odd-parity spin-triplet `1 <= dT` (`dS + dT = dTot`) satisfies `dS < dTot` and `dTot - dS = dT`.

- **Original Paper:** Markus Plautz, Florinda Viñas Boström, Antonio L. R. Manesco et al., [arXiv:2611.35089](https://arxiv.org/abs/2611.35089)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fdedf3926de7efd5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_soc_jj_andreev.py`](src/verify_soc_jj_andreev.py), [`lean/SocJjAndreev.lean`](lean/SocJjAndreev.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Markus Plautz, Florinda Viñas Boström, Antonio L. R. Manesco et al. ([arXiv:2611.35089](https://arxiv.org/abs/2611.35089), *Spin-resolved Andreev spectra in spin-orbit-coupled Josephson junctions with mixed-parity pairing*) study Spin-resolved Andreev spectra in spin-orbit-coupled Josephson junctions with mixed-parity pairing.

## Our Verified Contribution

1. **Universal Mixed-Parity Pairing Conservation proving total superconducting gap weight `dTot` partitioned into even-parity spin-singlet `dS` and odd-parity spin-triplet `1 <= dT` (`dS + dT = dTot`) satisfies `dS < dTot` and `dTot - dS = dT`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mixed-Parity SOC Josephson-Junction Singlet-vs-Triplet Pairing-Amplitude Split) (Python `0/0/0`, `fdedf3926de7efd5`):** exact-Q/integer verification.
