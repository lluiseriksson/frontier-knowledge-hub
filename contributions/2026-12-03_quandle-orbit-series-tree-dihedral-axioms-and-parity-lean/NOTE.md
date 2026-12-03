# Orbit Series Tree Invariant of Finite Quandles: Constructive Lean 4 Universal Dihedral Quandle Axioms, Mod-2 Orbit Splitting & Zero-Axiom [] R_8/R_16 Tree Invariants

- **Original Paper:** Baojun Li, Timur Nasybullov & Xueqi Yan, [arXiv:2612.03141](https://arxiv.org/abs/2612.03141)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7ba795243ceb5623`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_quandle_orbit_series_tree.py`](src/verify_quandle_orbit_series_tree.py), [`lean/QuandleOrbitSeriesTree.lean`](lean/QuandleOrbitSeriesTree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Baojun Li, Timur Nasybullov, and Xueqi Yan ([arXiv:2612.03141](https://arxiv.org/abs/2612.03141), *The orbit series tree as an invariant of quandles*) characterize which finite trees arise as orbit series trees `Gamma(Q)` of finite quandles `Q` in the class `tOS` and identify quandle families uniquely determined by their orbit series trees.

## Our Verified Contribution

1. **Universal Dihedral Quandle Axioms, Mod-2 Parity Orbit Splitting & Zero-Axiom `[]` `R_8`/`R_16` Tree Counts (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) ALL THREE quandle axioms (`a * a = a`, involutive right-invertibility `(a * b) * b = a`, and right self-distributivity `(a * b) * c = (a * c) * (b * c)`) for `a * b = 2*b - a` universally over `Int` (hence modulo every `n >= 1`); (b) exact parity invariance `(2*b - a) % 2 = a % 2` forcing every even dihedral quandle `R_{2m}` to split into even and odd orbits and certifying `R_2` is trivial; and (c) **ZERO-AXIOM `[]`** exact binary orbit-tree invariants for `Gamma(R_8)` (`4` trivial `R_2` leaves, `7` nodes) and `Gamma(R_{16})` (`8` leaves, `15` nodes).
2. **Exact `R_1..R_{16}` & 30-Alexander-Quandle Axiom + Orbit-Series-Tree Audit (Python `0/0/0`):** Verifies all 3 quandle axioms and computes exact `Inn(Q)` orbit-series trees for `R_1..R_{16}` (catching the exact `R_2` trivial halt!) plus 30 Alexander quandles `A(n, t)`.
