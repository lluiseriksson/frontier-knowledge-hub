# Andrews-Curtis Groups for Partially Commutative Groups: Constructive Lean 4 Universal Elementary-Move Unimodularity, Conjugation Abelianization Invariance & Zero-Axiom [] RAAG Kernel

- **Original Paper:** I. M. Buchinskiy, [arXiv:2612.04029](https://arxiv.org/abs/2612.04029)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8ac0a8a0f3cfa5c5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_andrews_curtis_raag.py`](src/verify_andrews_curtis_raag.py), [`lean/AndrewsCurtisRAAG.lean`](lean/AndrewsCurtisRAAG.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

I. M. Buchinskiy ([arXiv:2612.04029](https://arxiv.org/abs/2612.04029), *Andrews-Curtis Groups for Partially Commutative Groups*) investigates the natural epimorphism `FAC_k(G_Gamma) -> AC_k(G_Gamma)` for arbitrary partially commutative (right-angled Artin) groups `G_Gamma`.

## Our Verified Contribution

1. **Universal 2x2 AC-Move Determinant Preservation, Conjugation Abelianization Invariance & Zero-Axiom `[]` RAAG `G_{P_3}` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) row inversion and swap negate `det2`, while Nielsen transvection preserves `det2` identically (certifying `|det| = 1` unimodularity invariant of AC moves); (b) universal conjugation invariance of exponent-sum abelianization vectors in `Z^3`; and (c) **ZERO-AXIOM `[]`** exact verification of unimodular (`det = -1`) vs obstructed (`det = 4`) balanced presentations and `GL_3(Z)` elementary generators.
2. **18-Move `G_{P_3} = F_2 x Z` Word-Reduction & Unimodular Audit (Python `0/0/0`):** Verifies `|det| == 1` across 18 composed AC inversions, multiplications, and conjugations in `F_2 x Z` plus central-element invariance.
