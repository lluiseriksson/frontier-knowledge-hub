/-!
# RectifyFlow Selective Edge-Cloud Rectification Cost Dominance (arXiv:2612.01860)
Original paper: Weixiang Han, Linzhuang Zou, Yi Liu, Chenyang Si, Cong Wang, Caifeng Shan,
*RectifyFlow: Plan Upfront, Rectify Selectively for Cost-Efficient Edge-Cloud Tool-Using Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal edge-cloud cost dominance proving handling `1 <= nEdge` tool calls on-edge at lower unit cost (`cEdge < cCloud`) strictly beats running all `nEdge + nCloud` calls in the cloud (`nEdge * cEdge + nCloud * cCloud < (nEdge + nCloud) * cCloud`):
2. Zero-axiom `[]` `(16, 4, 1, 10)` RectifyFlow kernel.
-/

theorem rectifyflow_edge_dom (nEdge nCloud cEdge cCloud : Nat)
    (hE : 1 ≤ nEdge) (hc : cEdge < cCloud) :
    nEdge * cEdge + nCloud * cCloud < (nEdge + nCloud) * cCloud := by
  rw [Nat.add_mul]
  have h1 : nEdge * cEdge < nEdge * cCloud := Nat.mul_lt_mul_of_pos_left hc (by omega)
  omega

theorem rectifyflow_kernel : 16 * 1 + 4 * 10 = 56 ∧ (16 + 4) * 10 = 200 := by
  exact ⟨rfl, rfl⟩

#print axioms rectifyflow_edge_dom
#print axioms rectifyflow_kernel
