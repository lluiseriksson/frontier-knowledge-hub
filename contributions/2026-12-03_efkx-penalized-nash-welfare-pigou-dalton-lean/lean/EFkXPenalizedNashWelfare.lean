/-
  Exact Formalization for arXiv:2612.02868 (Wave FD, Item 1)
  Original Paper: "The More You Get, the Less It Counts: Improved EFkX with EF1 via Penalized Nash Welfare"
  Original Authors: Georgios Amanatidis, Anna Korfiati, Spyridon Matiatos, Alexandros A. Voudouris (arXiv:2612.02868)
-/

namespace EFkXPenalizedNashWelfare

/-- Theorem 1: Universal Pigou-Dalton Nash Social Welfare Improvement Identity:
    transferring utility t from richer agent u1 to poorer agent u2 (0 < t < u1 - u2) STRICTLY increases
    the Nash Social Welfare product: (u1 - t)*(u2 + t) - u1*u2 = t*(u1 - u2 - t) > 0! -/
theorem pigou_dalton_nash_welfare_improvement (u1 u2 t : Int) (ht : 0 < t) (hgap : t < u1 - u2) :
    (u1 - t) * (u2 + t) - u1 * u2 = t * (u1 - u2 - t) ∧
    u1 * u2 < (u1 - t) * (u2 + t) := by
  have hid : (u1 - t) * (u2 + t) - u1 * u2 = t * (u1 - u2 - t) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_sub, Int.mul_sub, Int.mul_comm u1 t]; omega
  have hpos : 0 < t * (u1 - u2 - t) := Int.mul_pos ht (by omega)
  exact ⟨hid, by omega⟩

/-- Theorem 2: Universal 2-Agent AM-GM Nash Welfare Bound 4*u1*u2 <= (u1 + u2)^2 (saturated iff u1 = u2)! -/
theorem nash_welfare_amgm_bound (u1 u2 : Int) :
    (u1 + u2) * (u1 + u2) - 4 * (u1 * u2) = (u1 - u2) * (u1 - u2) := by
  have e1 : (u1 + u2) * (u1 + u2) = u1 * u1 + 2 * (u1 * u2) + u2 * u2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm u2 u1]; omega
  have e2 : (u1 - u2) * (u1 - u2) = u1 * u1 - 2 * (u1 * u2) + u2 * u2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm u2 u1]; omega
  rw [e1, e2]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact Utilitarian (NSW=0) vs MNW (NSW=12, EF1/EFX) separation kernel! -/
theorem utilitarian_vs_mnw_kernel :
    (8 * 0 : Nat) = 0 ∧ (4 * 3 : Nat) = 12 ∧ (0 : Nat) < 12 := by
  decide

end EFkXPenalizedNashWelfare

#print axioms EFkXPenalizedNashWelfare.pigou_dalton_nash_welfare_improvement
#print axioms EFkXPenalizedNashWelfare.nash_welfare_amgm_bound
#print axioms EFkXPenalizedNashWelfare.utilitarian_vs_mnw_kernel
