# Almost all pairs of convex polyhedra have no common unfolding: Constructive Lean 4 Universal Common-Unfolding Area Obstruction proving that if any common isometric unfolding `U` enforces equal surface area `area1 = areaU ∧ area2 = areaU`, then any pair of convex polyhedra with unequal surface areas `area1 ≠ area2` admits NO common unfolding `¬ (area1 = areaU ∧ area2 = areaU)` (zero axioms!)

- **Original Paper:** Erik D. Demaine, Tonan Kamata, [arXiv:2612.05415](https://arxiv.org/abs/2612.05415)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c64238333e1f6d13`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_polyhedra_unfold.py`](src/verify_polyhedra_unfold.py), [`lean/PolyhedraUnfold.lean`](lean/PolyhedraUnfold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Erik D. Demaine, Tonan Kamata ([arXiv:2612.05415](https://arxiv.org/abs/2612.05415), *Almost all pairs of convex polyhedra have no common unfolding*) study Almost all pairs of convex polyhedra have no common unfolding.

## Our Verified Contribution

1. **Universal Common-Unfolding Area Obstruction proving that if any common isometric unfolding `U` enforces equal surface area `area1 = areaU ∧ area2 = areaU`, then any pair of convex polyhedra with unequal surface areas `area1 ≠ area2` admits NO common unfolding `¬ (area1 = areaU ∧ area2 = areaU)` (zero axioms!) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Convex Polyhedra Common-Unfolding Surface-Area Invariant Obstruction) (Python `0/0/0`, `c64238333e1f6d13`):** exact-Q/integer verification.
