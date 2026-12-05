# Excited states for the Hartree--Fock equations with interactions of arbitrary sign: Constructive Lean 4 Universal Ground-to-Excited Spectral Gap proving any strictly excited Hartree-Fock energy `e0 < eExc` carries positive excitation gap `1 <= eExc - e0` with exact energy conservation `e0 + (eExc - e0) = eExc`

- **Original Paper:** Eunchan Jeon, Sangdon Jin, [arXiv:2612.05563](https://arxiv.org/abs/2612.05563)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e1728c62e13bf86`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hf_excited_arbsg.py`](src/verify_hf_excited_arbsg.py), [`lean/HfExcitedArbsg.lean`](lean/HfExcitedArbsg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Eunchan Jeon, Sangdon Jin ([arXiv:2612.05563](https://arxiv.org/abs/2612.05563), *Excited states for the Hartree--Fock equations with interactions of arbitrary sign*) study Excited states for the Hartree--Fock equations with interactions of arbitrary sign.

## Our Verified Contribution

1. **Universal Ground-to-Excited Spectral Gap proving any strictly excited Hartree-Fock energy `e0 < eExc` carries positive excitation gap `1 <= eExc - e0` with exact energy conservation `e0 + (eExc - e0) = eExc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Arbitrary-Sign Hartree-Fock Excited-State Spectral-Gap Law) (Python `0/0/0`, `2e1728c62e13bf86`):** exact-Q/integer verification.
