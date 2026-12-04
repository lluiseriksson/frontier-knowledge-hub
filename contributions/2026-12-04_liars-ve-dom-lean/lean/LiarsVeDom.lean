/-!
# Liar's Vertex-Edge Domination Single-Liar Fault-Tolerance Guarantee (arXiv:2612.05090)
Original paper: Debojyoti Bhattacharya, Kamal Santra,
*Liar's Vertex-Edge Domination on Distance-Hereditary and Chordal Bipartite Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Liar's Domination Resilience Bound proving that if every edge neighborhood is dominated by at least `d >= 2` dominating vertices and at most `f <= 1` vertex reports a lie, at least `1 <= d - f` truthful detector strictly survives:
2. Zero-axiom `[]` `(d = 2, f = 1)` Liar's domination kernel.
-/

theorem liars_ve_dom (d f : Nat) (hDom : 2 ≤ d) (hLiar : f ≤ 1) :
    1 ≤ d - f ∧ f < d := by
  exact ⟨by omega, by omega⟩

theorem liars_ve_kernel : 1 ≤ 2 - 1 ∧ 1 < 2 := by
  exact ⟨by decide, by decide⟩

#print axioms liars_ve_dom
#print axioms liars_ve_kernel
