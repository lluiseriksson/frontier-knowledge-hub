# Sweep #465 — Optimal Aerial Coverage: Unconditional 6D->4D Minkowski Lifting (O(n^{5/3}) -> O(n^{3/2}) Sharpening) & Past-Light-Cone Guard Repair in Lean 4 (`arXiv:2612.01700`)

- **Date (UTC):** 2026-12-02T22:32:00Z
- **Original author(s):** O. Aichholzer, L. E. Caraballo, J. M. Díaz-Báñez & R. Fabila-Monroy ([arXiv:2612.01700](https://arxiv.org/abs/2612.01700))
- **Contribution:** `contributions/2026-12-02_aerial-coverage-4d-minkowski-lifting-n32-sharpening-and-past-cone-repair-lean` (#448)
- **Verification:** Python `0/0/0` (`c74e31ea2a2ab5f3`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **UNCONDITIONAL `O(n^{5/3}) -> O(n^{3/2})` SHARPENING & PAST-LIGHT-CONE REPAIR (Lean 4 `5/5`, `0 Classical.choice`, `1` axiom-free):** reduces Lemma `lem:|E|`'s `R^6` lifting `(x,y,t,x^2,y^2,t^2)` to `R^4` `(x,y,t,x^2+y^2-t^2)`, cutting Matoušek's runtime by a full `n^{1/6}` factor to `O(n^{3/2} (log n)^{c'+1} + |E|)`, identifies & repairs the missing `t_1 <= t_2` past-light-cone guard, and proves future-light-cone transitivity via 2D Cauchy-Schwarz.
  - **10,000-Pair Equivalence & 12-Scene Exhaustive Audit (`0/0/0`):** verifies 6D == 4D lifting bit-for-bit across `10,000` pairs (`2,860` past-cone false positives caught), verifies DAG transitivity (`|E| = 45`), and matches topological DP (`opt = 18`) against brute force over all `2^{12}` subsets.
