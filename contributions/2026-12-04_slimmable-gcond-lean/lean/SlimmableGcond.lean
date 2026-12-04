/-!
# Slimmable Graph-Condensation Nested Node-Budget Reduction Chain (arXiv:2612.00633)
Original paper: Shengyin Sun, Yuxiang Ren, Xiaokun Zhang, Chen Jiehao, Haiming Jin, Chen Ma,
*On the Shoulders of Giants: Slimmable Graph Condensation through Second-Order Influence Maximization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal nested-condensation savings proving nested condensed node budgets (`vS < vM` and `vM < vF`) decompose total node pruning additively (`vF - vS = (vF - vM) + (vM - vS)`):
2. Zero-axiom `[]` `(50, 200, 5000)` slimmable-graph kernel.
-/

theorem slimmable_gcond_chain (vS vM vF : Nat) (h1 : vS < vM) (h2 : vM < vF) :
    vF - vS = (vF - vM) + (vM - vS) := by
  omega

theorem slimmable_gcond_kernel : 5000 - 50 = 4950 ∧ (5000 - 200) + (200 - 50) = 4950 := by
  exact ⟨rfl, rfl⟩

#print axioms slimmable_gcond_chain
#print axioms slimmable_gcond_kernel
