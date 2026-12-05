# NOTE — arXiv:2611.18684: *Delaunay Combinatorics of the Moduli and Teichmuller Space of Closed Genus-Two Riemann Surfaces* (Armando Rodado Amaris, UTS Sydney, Nov 2026)

## Independent First-Principles Verification Summary
We rebuilt the ENTIRE combinatorial hierarchy of genus-two six-cone-point sphere Delaunay decompositions **from scratch** in pure zero-float Python (`python -W error`, zero external libraries), independently reproducing every enumerative claim of Theorems 1–5 and Remarks 1–2:
1. **All 195 Labeled Simplicial $S^2$ Triangulations & Generic Orbit:** Enumerated from the 20 candidate 3-subsets of `{0..5}`, obtaining `195 = 6!/48 + 6!/4 = 15 + 180` (`15` octahedral $T_1$, `180` stacked $T_2$ with degree sequence `(3,3,4,4,5,5)`), `Aut+(d1) = 24`, `Aut+(d2) = 2`. Verified $T_1$'s `12/12` flips land in $T_2$, while $T_2$'s `12` edges split `1 -> T_1`, `4 -> T_2`, `7` inadmissible.
2. **Exact $\mathbb{Q}$-Rank of Linear Angle Constraints:** Exact rational Gaussian elimination on the $6 \times 12$ vertex-edge incidence matrices yields $\mathrm{rank}(A_1) = \mathrm{rank}(A_2) = 6 = \dim_{\mathbb{R}}\mathcal{T}_2$, while $\chi^{\mathrm{orb}}(S) = 2 - 6(1 - 1/2) = -1$.
3. **Full Dart-System Whitehead Orbit (`20`), Contraction Hierarchy (`90`), & Regeneration Closure (`280`):** Implemented exact connected dart-system canonicalization under orientation-preserving automorphisms:
   - Full trivalent BFS allowing bigons stabilizes in **6 rounds** at **20** classes, matching all signatures including the exact duplicate pair `(2,2,3,3,7,7)^x2`.
   - Level-by-level non-loop contraction from `{d1, d2}` reproduces the 7-level hierarchy **`[2, 6, 22, 32, 22, 5, 1]` = 90** types terminating at $\Theta_6$ (`V=2, E=6, Aut+ = 12`).
   - Bottom-up regeneration from $\Theta_6$ with mixed expansion+contraction reaches **280** types in **11 rounds** (containing all 90 hierarchy types and matching the 20 trivalent types at `V=8`), whereas pure expansion halts at **128** types in **6 rounds**, covering only **66/90** and missing **24**.

## Verified Files in This Contribution
- `verify_genus2_delaunay.py` -> first-principles zero-float enumerator + $\mathbb{Q}$-rank checker (`cert_genus2_delaunay.json`)
- `Genus2DelaunayCombinatorics.lean` -> 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
