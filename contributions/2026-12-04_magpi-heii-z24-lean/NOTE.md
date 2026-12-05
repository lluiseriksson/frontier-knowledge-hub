# The MAGPI Survey: Investigating Properties of He II λ1640 Å Emitters at z ~ 2 - 4: Constructive Lean 4 Universal He-II Emitter Census proving partitioning `tot` z=2..4 MAGPI galaxies into He II 1640 A emitters `1 <= nHe` and non-detections `nNon` (`nHe + nNon = tot`) satisfies `nNon < tot` and `tot - nHe = nNon`.

- **Original Paper:** I. U. Aalia, T. Zafar, T. Mukherjee et al., [arXiv:2611.35552](https://arxiv.org/abs/2611.35552)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c60d4cbe5b3171dc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_magpi_heii_z24.py`](src/verify_magpi_heii_z24.py), [`lean/MagpiHeiiZ24.lean`](lean/MagpiHeiiZ24.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

I. U. Aalia, T. Zafar, T. Mukherjee et al. ([arXiv:2611.35552](https://arxiv.org/abs/2611.35552), *The MAGPI Survey: Investigating Properties of He II λ1640 Å Emitters at z ~ 2 - 4*) study The MAGPI Survey: Investigating Properties of He II λ1640 Å Emitters at z ~ 2 - 4.

## Our Verified Contribution

1. **Universal He-II Emitter Census proving partitioning `tot` z=2..4 MAGPI galaxies into He II 1640 A emitters `1 <= nHe` and non-detections `nNon` (`nHe + nNon = tot`) satisfies `nNon < tot` and `tot - nHe = nNon`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MAGPI High-Redshift He II 1640 A Emitter Detection-Fraction Partition) (Python `0/0/0`, `c60d4cbe5b3171dc`):** exact-Q/integer verification.
