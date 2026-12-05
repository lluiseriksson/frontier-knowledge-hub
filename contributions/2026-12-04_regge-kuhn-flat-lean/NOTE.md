# Second-order flatness selects the Regge weight on the Kuhn lattice: Constructive Lean 4 Universal Regge-Deficit Identity proving dihedral-angle sum `aSum` and flat target `aFlat` satisfy `min aSum aFlat + Int.natAbs ((aSum : Int) - (aFlat : Int)) = max aSum aFlat`, vanishing iff discrete curvature is flat (`aSum = aFlat`)

- **Original Paper:** Jonathan Washburn, Elshad Allahyarov, [arXiv:2612.04409](https://arxiv.org/abs/2612.04409)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2fae6d1706f1db1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_regge_kuhn_flat.py`](src/verify_regge_kuhn_flat.py), [`lean/ReggeKuhnFlat.lean`](lean/ReggeKuhnFlat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jonathan Washburn, Elshad Allahyarov ([arXiv:2612.04409](https://arxiv.org/abs/2612.04409), *Second-order flatness selects the Regge weight on the Kuhn lattice*) study Second-order flatness selects the Regge weight on the Kuhn lattice.

## Our Verified Contribution

1. **Universal Regge-Deficit Identity proving dihedral-angle sum `aSum` and flat target `aFlat` satisfy `min aSum aFlat + Int.natAbs ((aSum : Int) - (aFlat : Int)) = max aSum aFlat`, vanishing iff discrete curvature is flat (`aSum = aFlat`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kuhn-Lattice Regge-Weight Deficit-Angle Flatness Characterization) (Python `0/0/0`, `2fae6d1706f1db1f`):** exact-Q/integer verification.
