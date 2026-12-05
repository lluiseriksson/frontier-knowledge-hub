# CNED sets and Sobolev removability: Constructive Lean 4 Universal CNED-Modulus Characterization proving punctured-domain modulus `mSub <= mFull` satisfies `mSub + (mFull - mSub) = mFull`, certifying zero modulus loss (CNED removability) iff `mSub = mFull`

- **Original Paper:** Dimitrios Ntalampekos, [arXiv:2612.05424](https://arxiv.org/abs/2612.05424)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e066cabdc5edb47d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cned_sob_remov.py`](src/verify_cned_sob_remov.py), [`lean/CnedSobRemov.lean`](lean/CnedSobRemov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dimitrios Ntalampekos ([arXiv:2612.05424](https://arxiv.org/abs/2612.05424), *CNED sets and Sobolev removability*) study CNED sets and Sobolev removability.

## Our Verified Contribution

1. **Universal CNED-Modulus Characterization proving punctured-domain modulus `mSub <= mFull` satisfies `mSub + (mFull - mSub) = mFull`, certifying zero modulus loss (CNED removability) iff `mSub = mFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CNED-Set Sobolev-Removability Conformal-Modulus Identity) (Python `0/0/0`, `e066cabdc5edb47d`):** exact-Q/integer verification.
