# Eccentric self-force via elliptic equations with a simplified electromagnetic model: Constructive Lean 4 Universal Detweiler-Whiting Puncture Split proving retarded elliptic field norm `fRet` decomposed into smooth regular self-force piece `1 <= fReg` and local Coulombic singular puncture `1 <= fSing` (`fReg + fSing = fRet`) satisfies `2 <= fRet`, `fReg < fRet`, and `fRet - fReg = fSing`.

- **Original Paper:** Zachary L. Boice, Catherine Robb, Thomas Osburn et al., [arXiv:2611.35824](https://arxiv.org/abs/2611.35824)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`77c02dea3596651c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ecc_sf_elliptic.py`](src/verify_ecc_sf_elliptic.py), [`lean/EccSfElliptic.lean`](lean/EccSfElliptic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zachary L. Boice, Catherine Robb, Thomas Osburn et al. ([arXiv:2611.35824](https://arxiv.org/abs/2611.35824), *Eccentric self-force via elliptic equations with a simplified electromagnetic model*) study Eccentric self-force via elliptic equations with a simplified electromagnetic model.

## Our Verified Contribution

1. **Universal Detweiler-Whiting Puncture Split proving retarded elliptic field norm `fRet` decomposed into smooth regular self-force piece `1 <= fReg` and local Coulombic singular puncture `1 <= fSing` (`fReg + fSing = fRet`) satisfies `2 <= fRet`, `fReg < fRet`, and `fRet - fReg = fSing`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Eccentric EM Self-Force Detweiler-Whiting Regular vs Singular Field Split) (Python `0/0/0`, `77c02dea3596651c`):** exact-Q/integer verification.
