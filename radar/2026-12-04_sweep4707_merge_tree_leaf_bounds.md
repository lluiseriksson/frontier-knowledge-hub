# Sweep #4707 — Sharp Leaf Bounds & Intrinsic Distances for Merge Trees (`arXiv:2612.05838`, Cycle #333)

- **Date:** 2026-12-04
- **Authors & Paper:** Santiago Pineda Montoya, Edisson Gallego González, Jaiberth Porras Barrera & Johan Heriberto Rúa Muñoz, *Sharp Leaf Bounds and Intrinsic Distances for Merge Trees*, `arXiv:2612.05838` (`math.AT`, `math.CO`)
- **Contribution:** [#4605 — `contributions/2026-12-04_merge_tree_leaf_bounds/NOTE.md`](../contributions/2026-12-04_merge_tree_leaf_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4732` | **Lemma ID:** `LEM-2026-12-04-333315693`
- **Verification:** **CLEAN PASS** — pure-stdlib `Fraction` minimax verifier `OVERALL: ALL PASS` (SHA-256 `fbec123703f62065c79f50dff8534bdff0b348b6a690d706204f3491a24af53b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Exhaustive `729`-Map Replay of Proposition `prop:example` (`T9`–`T14`):** Independently implemented `E(sigma,tau)`, `A, B`, `Table tab:witness` triples `(alpha^w, beta^w, kappa^w)`, and `Lambda_k(sigma,tau)` across all `729` leaf-map pairs (`3^3 * 3^3`): confirmed `723` excluded at capacity `3` by `E >= 17/2` and all `6` surviving by `Q={2,3,bar2,bar3}` (`lambda = 17/2`), giving `d_3 = 17/2 > 5 = d_4 = d_I`, plus exact reproduction of `2A, 2B`, all `13` cells of Table `tab:k3`, and all `11` cells of Table `tab:k4`.
2. **Sharp Geodesic Capacity `n+m-1` & Factor-2 Universality (`Thm thm:capacity`, `Thm thm:factortwo`, `T1`–`T8`, `T17`–`T19`):** Proved universal `1`-Lipschitz max-path bound `|max(A-t, B-L+t) - max(A-t', B-L+t')| <= |t - t'|` (`T19`), `L < a + b` threshold midpoint solvability (`T3`), canonical comb `2*delta` lower gap (`T5`–`T6`), and verified sharp comb families `(2,2)`, `(2,3)` exact distances.
3. **Nested Fibre Separation `sep_{r+1}` vs `sep_k` (`Ex ex:nested3`, `Thm thm:nested`, `T15`–`T16`):** Independently solved `D = {[0,inf), [1000,3000), [2000,2020)}` via all `729` leaf maps, confirming `d_3 = 20 = ell_*` vs `d_4 = 10 = ell_*/2`.
