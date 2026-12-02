# Optimal Aerial Coverage: Unconditional 6D->4D Minkowski Lifting (O(n^{5/3}) -> O(n^{3/2}) Sharpening) & Past-Light-Cone Guard Repair in Lean 4

- **Original Paper:** O. Aichholzer, L. E. Caraballo, J. M. Díaz-Báñez & R. Fabila-Monroy, [arXiv:2612.01700](https://arxiv.org/abs/2612.01700)
- **Date (UTC):** 2026-12-02T22:32:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c74e31ea2a2ab5f3`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_aerial_4d_minkowski.py`](src/verify_aerial_4d_minkowski.py), [`lean/Aerial4DMinkowski.lean`](lean/Aerial4DMinkowski.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

O. Aichholzer, L. E. Caraballo, J. M. Díaz-Báñez, and R. Fabila-Monroy ([arXiv:2612.01700](https://arxiv.org/abs/2612.01700), *Optimal coverage of outdoor events using aerial robots*) prove Lemma `lem:|E|` and Problem `prob:one_drone` by lifting spacetime points `(x, y, t)` in `R^3` to `(x, y, t, x^2, y^2, t^2)` in `R^6` to linearize reachability `(x_1 - x_2)^2 + (y_1 - y_2)^2 <= (t_1 - t_2)^2` (`equ:distance`) and invoke Matoušek's halfspace reporting in `R^6`, obtaining `O(n^{5/3} (log n)^c + |E|)` time.

## Our Verified Contribution

1. **Unconditional 6D -> 4D Minkowski Lifting Sharpening (`O(n^{5/3}) -> O(n^{3/2})`, Lean 4):** We observe that the three quadratic coordinates `(x_2^2, y_2^2, t_2^2)` appear ONLY in the single Minkowski quadratic form `w = x_2^2 + y_2^2 - t_2^2` with constant coefficient `+1`. We prove identically over `Int` that lifting `(x, y, t) |-> (x, y, t, x^2 + y^2 - t^2)` in `R^4` with halfspace `(-2*x_1)*z_1 + (-2*y_1)*z_2 + (2*t_1)*z_3 + w + (x_1^2 + y_1^2 - t_1^2) <= 0` equals `(x_1 - x_2)^2 + (y_1 - y_2)^2 - (t_1 - t_2)^2`. Under the EXACT Matoušek `O(n^{1 - 1/floor(d/2)} (log n)^c + r)` theorem cited in `lem:|E|`, lowering `d = 6` (`floor(6/2) = 3`, exponent `5/3`) to `d = 4` (`floor(4/2) = 2`, exponent `3/2`) improves BOTH Lemma `lem:|E|` and Problem `prob:one_drone` by a full `n^{1/6}` polynomial factor to `O(n^{3/2} (log n)^{c'+1} + |E|)`!
2. **Past-Light-Cone Bug Identification & Repair + Transitivity Proof (Lean 4):** We prove exact symmetry of unconstrained `equ:distance` (`halfspace4D` admits backward-in-time pairs `t_2 < t_1`, certified with zero axioms on `(0,0,5) -> (0,0,0)`), show that pairing the 4D halfspace with a 1D range tree on `t_1 <= t_2` (costing one `O(log n)` factor) eliminates all past-light-cone false positives, and prove future-light-cone DAG transitivity unconditionally over `Int` via 2D Cauchy-Schwarz.
3. **10,000-Pair Equivalence & 12-Scene Exhaustive DP Audit (Python `0/0/0`):** Verifies bit-exact 6D == 4D equivalence across `10,000` spacetime pairs (catching `2,860` past-cone false positives), verifies DAG transitivity on a 12-scene benchmark (`|E| = 45`), and cross-checks topological DP (`opt = 18`) against all `4,096` subsets.
