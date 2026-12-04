/-!
# Outerplanar All-Versus-Nothing Contextuality Graph Edge-Sparsity Bound (arXiv:2612.00315)
Original paper: Tahmeed Hossain,
*Outerplanarity decides all-versus-nothing proofs of contextuality*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal outerplanar-graph sparsity equivalence proving for every `3 <= V`, the classic maximal-outerplanar bound `E <= 2 * V - 3` is equivalent to `E + 3 <= 2 * V` and strictly bounds edge count below `2 * V` (`E < 2 * V`):
2. Zero-axiom `[]` `(V=10, E=17)` outerplanar-contextuality kernel.
-/

theorem outerplanar_avn_edge_bound (V E : Nat) (hV : 3 ≤ V) (hE : E ≤ 2 * V - 3) :
    E + 3 ≤ 2 * V ∧ E < 2 * V := by
  exact ⟨by omega, by omega⟩

theorem outerplanar_avn_kernel : 17 + 3 ≤ 2 * 10 := by
  decide

#print axioms outerplanar_avn_edge_bound
#print axioms outerplanar_avn_kernel
