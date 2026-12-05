# google-deepmind/formal-papers PaperLib: Affine Monoid Unit-Group Dimension Additivity (Constructive Lean 4.36.0 Rank Split)

- **Original Source:** Google DeepMind PaperLib Contributors, [github:google-deepmind/formal-papers/UnitSplitting](https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/Algebra/AffineMonoid/Seminormal/UnitSplitting.lean)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`93a84b5a97b7106b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_unit_split_dim.py`](src/verify_gdm_unit_split_dim.py), [`lean/GdmUnitSplitDim.lean`](lean/GdmUnitSplitDim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([google-deepmind/formal-papers](https://github.com/google-deepmind/formal-papers), `PaperLib/Algebra/AffineMonoid/Seminormal/UnitSplitting.lean`) proves `dim M = dim(AddUnits M) + dim(ReducedAddMonoid M)` in Lean 4.36.0.

## Our Verified Contribution

1. **Universal Direct-Product Dimension Additivity Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Unit-vs-Reduced Monoid Dimension Audit (Python `0/0/0`, `93a84b5a97b7106b`):** exact-Q/integer verification.
