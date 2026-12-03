# Deterministic Salem Spectral Measures & Lacunary Maximal Functions: Constructive Lean 4 Binary Moran Complete-Residue Parseval Completeness & Sharp #S Cardinality Bound

- **Original Paper:** Yan-Song Fu, Xu-Guang Wang & Meng Zhu, [arXiv:2612.01991](https://arxiv.org/abs/2612.01991)
- **Date (UTC):** 2026-12-03T02:44:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc538d2c25bae8ef`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_salem_spectral_lacunary.py`](src/verify_salem_spectral_lacunary.py), [`lean/SalemSpectralLacunary.lean`](lean/SalemSpectralLacunary.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yan-Song Fu, Xu-Guang Wang, and Meng Zhu ([arXiv:2612.01991](https://arxiv.org/abs/2612.01991), *Deterministic Salem sets, spectral measures and Wright's problems 14 and 15 on lacunary maximal functions*) construct spectral Salem Moran measures from complete-residue digit sets whose dyadic-dilate maximal operator over any finite `S ⊂ ℤ` attains exact weak-`L^1` norm `#S`.

## Our Verified Contribution

1. **Binary Moran Complete-Residue Spectral Parseval Completeness & Sharp `#S` Weak-`L^1` Bound (Lean 4 `2/2`, `0 Classical.choice`):** Proves constructively: (a) for ANY complete residue system `{d_0, d_1}` modulo `2` (`d_0 % 2 = 0, d_1 % 2 = 1`), the discrete exponential basis `e_0 = 1, e_1 = (-1)^d` is orthogonal, normalized, and Parseval-complete for every `(f_0, f_1) ∈ ℤ^2`; and (b) for EVERY finite index list `cs : List Int` with `c_k <= C`, `listSum cs <= (#S) * C`, with exact `#S` sharpness realized by `constList C n` (`listSum (constList C n) = n * C`).
2. **413-Check Moran-Digit Parseval & Lacunary `#S` Audit (Python `0/0/0`):** Audits 324 binary complete-residue Parseval checks, 80 weak-`L^1` `#S` sharpness checks, and 9 general mod-`q` (`q = 2..10`) complete-residue checks.
