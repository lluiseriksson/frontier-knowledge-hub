# Strong Altermagnetic Spin Splitting and How It Arises from Nonmagnetic Atoms: Constructive Lean 4 Universal Altermagnetic Sublattice Composition proving partitioning `tot` unit-cell atoms into magnetic ions `mag` and anisotropic nonmagnetic ligand atoms `1 <= lig` (`mag + lig = tot`) satisfies `mag < tot` and `tot - mag = lig`.

- **Original Paper:** Jonathan P. Mock, Wells Hero, Colin Lange et al., [arXiv:2611.40096](https://arxiv.org/abs/2611.40096)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa2b838a77067aa4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_alterm_nonmag.py`](src/verify_alterm_nonmag.py), [`lean/AltermNonmag.lean`](lean/AltermNonmag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jonathan P. Mock, Wells Hero, Colin Lange et al. ([arXiv:2611.40096](https://arxiv.org/abs/2611.40096), *Strong Altermagnetic Spin Splitting and How It Arises from Nonmagnetic Atoms*) study Strong Altermagnetic Spin Splitting and How It Arises from Nonmagnetic Atoms.

## Our Verified Contribution

1. **Universal Altermagnetic Sublattice Composition proving partitioning `tot` unit-cell atoms into magnetic ions `mag` and anisotropic nonmagnetic ligand atoms `1 <= lig` (`mag + lig = tot`) satisfies `mag < tot` and `tot - mag = lig`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Altermagnet Unit-Cell Magnetic vs Symmetry-Breaking Nonmagnetic Atom Conservation) (Python `0/0/0`, `aa2b838a77067aa4`):** exact-Q/integer verification.
