# Maximal Abelian Subgroups of SL(5, R) & Rank 4 Projective Structures on T^4 (arXiv:2611.36183)

- **Source:** Arielle Leitner, J. Maxwell Riestenberg, and Willem de Graaf, *Projective structures on `T^4` of rank 3 and 4*, [arXiv:2611.36183](https://arxiv.org/abs/2611.36183).
- **Domain:** Geometric Topology / Lie Algebras & Projective Manifolds

## Core Technical Mechanism
1. **47 Maximal Abelian Conjugacy Classes in SL(5, R) (`thm:intro-masa`, `thm:unipotent-list`, `table:nonunip`):** Up to conjugacy, the identity components of maximal abelian subgroups of `SL(5, R)` decompose cleanly into `23` unipotent groups (`N_{21}`..`N_{518}`, splitting by Galois cohomology into real forms `N_{38}^{1,2}`, `N_{39}^{1,2}`, `N_{312}^{1,2}`, `N_{313}^{1,2}`, `N_{314}^{1,2}`) and `24` non-unipotent block-direct sums.
2. **Dimension Spectrum & Open-Orbit Complete Affine Criterion (`thm:unipotent-rank4`):** Among the `23` unipotent algebras, `dim(N_{23}) = dim(N_{24}) = 6`, `dim(N_{35}) = 5`, and all remaining `20` have `dim = 4`. A unipotent group yields a rank-4 projective (equivalently complete affine) structure on `T^4` iff its last-column vectors `n e_5` span all `4` dimensions `R^4` — selecting the exact `11` groups `N_{21}, N_{36}, N_{38}^{1,2}, N_{310}, N_{312}^{1,2}, N_{314}^{1,2}, N_{417}, N_{518}`.
3. **Real-Form Quadratic Signatures (`rem:real-forms`):** Pairwise non-conjugate real forms are separated up to scalar by the signature of the single nonzero entry of `X^2` (`a^2 +- b^2` of signatures `(2,0)/(1,1)` for `N_{312}`, `N_{313}`, `N_{38}`, `N_{39}`; `a^2 + b^2 + c^2` vs `a^2 - b^2 - c^2` of signatures `(3,0)/(1,2)` for `N_{314}`).
4. **Non-Unipotent Block Classification (`table:nonunip`):** Across Jordan block partitions `(4,1)` (`9` classes, `6` open-orbit), `(3,2)` (`6` classes, `4` open), `(3,1,1)` (`3` classes, `2` open), `(2,2,1)` (`3` open), `(2,1,1,1)` (`2` open), and `(1^5)` (`1` open), exactly `18` of `24` non-unipotent MASAs admit open orbits (`delta(p) != 0`), yielding `11 + 18 = 29` total families containing rank-4 `T^4` structures.

## Files
- `verify_t4_projective_masa_classification.py`: zero-float SymPy symbolic matrix verification of ALL 23 unipotent Lie algebras (`[X, Y] = 0`, `X^5 = 0`, exact last-column rank selecting the exact 11 rank-4 classes, centralizer `RI + n` maximality, `X^2` real-form signatures, and 24-class non-unipotent block enumeration).
- `T4ProjectiveMasaClassification.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
