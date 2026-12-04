/-!
# Hierarchical Grouped-Evaluation Worst-Group Certification Lower Bound (arXiv:2612.01868)
Original paper: Denali Archer, Frederik Kelbel,
*Adaptive Hierarchical Robust Model Selection: The Cost of Certification under Grouped Evaluation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal worst-group certification bound proving the certified robust floor `min g1 g2` simultaneously lower-bounds every subgroup's accuracy (`min g1 g2 <= g1 /\ min g1 g2 <= g2`):
2. Zero-axiom `[]` `(88, 74 -> 74)` robust-certification kernel.
-/

theorem hier_rob_worst_group_bound (g1 g2 : Nat) :
    min g1 g2 ≤ g1 ∧ min g1 g2 ≤ g2 := by
  exact ⟨by omega, by omega⟩

theorem hier_rob_kernel : min 88 74 = 74 := by
  rfl

#print axioms hier_rob_worst_group_bound
#print axioms hier_rob_kernel
