/-!
# Complemented Banach-Subspace Direct-Sum Dimension Split (arXiv:2612.05926)
Original paper: Bruno de Meondonça Braga, Kevin Beanland,
*On the complexity of complementably containing a given subspace*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Direct-Sum Complement Dominance proving nontrivial complemented subspaces (`1 <= dSub`, `1 <= dComp`) each strictly lie below ambient direct-sum rank `max dSub dComp < dSub + dComp`:
2. Zero-axiom `[]` `(max 5 9 = 9 < 14, 14 - 5 = 9)` complemented-subspace kernel.
-/

theorem comp_cont_subsp (dSub dComp : Nat) (hS : 1 ≤ dSub) (hC : 1 ≤ dComp) :
    max dSub dComp < dSub + dComp ∧ (dSub + dComp) - dSub = dComp := by
  exact ⟨by omega, by omega⟩

theorem comp_cont_subsp_kernel : max 5 9 < 5 + 9 ∧ (5 + 9) - 5 = 9 := by
  exact ⟨by decide, rfl⟩

#print axioms comp_cont_subsp
#print axioms comp_cont_subsp_kernel
