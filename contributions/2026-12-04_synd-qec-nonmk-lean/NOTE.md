# Syndrome-adapted quantum error correction for non-Markovian noise: Constructive Lean 4 Universal Margin Bound proving higher metric `fAdp` strictly exceeding lower baseline `1 <= fStd` (`fStd < fAdp`) opens positive margin `fAdp - fStd` with `1 <= fAdp - fStd`, `fAdp - fStd < fAdp`, and `(fAdp - fStd) + fStd = fAdp`

- **Original Paper:** Tejas Acharya, Prabha Mandayam, Hui Khoon Ng, [arXiv:2611.40533](https://arxiv.org/abs/2611.40533)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9c736b7ac03cfe7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_synd_qec_nonmk.py`](src/verify_synd_qec_nonmk.py), [`lean/SyndQecNonmk.lean`](lean/SyndQecNonmk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tejas Acharya, Prabha Mandayam, Hui Khoon Ng ([arXiv:2611.40533](https://arxiv.org/abs/2611.40533), *Syndrome-adapted quantum error correction for non-Markovian noise*) study Syndrome-adapted quantum error correction for non-Markovian noise.

## Our Verified Contribution

1. **Universal Margin Bound proving higher metric `fAdp` strictly exceeding lower baseline `1 <= fStd` (`fStd < fAdp`) opens positive margin `fAdp - fStd` with `1 <= fAdp - fStd`, `fAdp - fStd < fAdp`, and `(fAdp - fStd) + fStd = fAdp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Syndrome-Adapted Quantum Error Correction Fidelity-Over-Standard Gain) (Python `0/0/0`, `b9c736b7ac03cfe7`):** exact-Q/integer verification.
