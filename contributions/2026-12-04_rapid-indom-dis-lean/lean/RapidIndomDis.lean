/-!
# RAPID Fast In-Domain Distillation Student-vs-Teacher Inference Savings (arXiv:2612.06138)
Original paper: Felix B. Mueller, Jan F. Meier, Alexander Ecker, Timo Lüddecke,
*RAPID: How to distill models in-domain (fast)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal In-Domain Distillation Inference Gain proving deploying a distilled student (`cStu < cTch`) across `N >= 1` in-domain queries strictly reduces inference compute `N * cStu < N * cTch` by exact `N * (cTch - cStu)`:
2. Zero-axiom `[]` `(1000 * 12 + 1000 * 84 = 1000 * 96)` RAPID-distillation kernel.
-/

theorem rapid_indom_dis (N cStu cTch : Nat) (hN : 1 ≤ N) (hC : cStu < cTch) :
    N * cStu < N * cTch ∧ N * cStu + N * (cTch - cStu) = N * cTch := by
  have h1 : N * cStu < N * cTch := Nat.mul_lt_mul_of_pos_left hC (by omega)
  have h2 : N * cStu + N * (cTch - cStu) = N * cTch := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hC)]
  exact ⟨h1, h2⟩

theorem rapid_indom_dis_kernel : 1000 * 12 < 1000 * 96 ∧ 1000 * 12 + 1000 * (96 - 12) = 1000 * 96 := by
  exact ⟨by decide, rfl⟩

#print axioms rapid_indom_dis
#print axioms rapid_indom_dis_kernel
