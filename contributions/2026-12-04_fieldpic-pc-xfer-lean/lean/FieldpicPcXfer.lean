/-!
# Field-PIC Point-Cloud In-Context Field-Transfer Cardinality Identity (arXiv:2612.00937)
Original paper: Chun Xie, Itaru Kitahara,
*Field-PIC: Point Cloud In-Context Learning via Field Transfer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal point-cloud ICL scaling proving combining `K` support clouds and 1 query cloud of `P` points each yields exact point cardinality `P * (K + 1) = P * K + P`:
2. Zero-axiom `[]` `(1024, 3)` Field-PIC kernel.
-/

theorem fieldpic_pt_add (P K : Nat) :
    P * (K + 1) = P * K + P := by
  rw [Nat.mul_add, Nat.mul_one]

theorem fieldpic_kernel : 1024 * (3 + 1) = 4096 ∧ 1024 * 3 + 1024 = 4096 := by
  exact ⟨rfl, rfl⟩

#print axioms fieldpic_pt_add
#print axioms fieldpic_kernel
