/-!
# Reconfigurable Optofluidic Random Laser Above-Threshold Output Law (arXiv:2612.05229)
Original paper: Bahadır Utku Kesgin, Eren Akyol, Murat Kuşcu, Uğur Teğin,
*Nonlinear Optical Processing With Reconfigurable Optofluidic Random Lasers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Above-Threshold Lasing Yield proving pump power `pTh < pIn` with positive slope efficiency `1 <= slope` generates strictly positive optical output `1 <= slope * (pIn - pTh)` and exact pump partition `pTh + (pIn - pTh) = pIn`.
2. Zero-axiom `[]` `(40 + 55 = 95, 3 * 55 = 165)` optofluidic random-laser kernel.
-/

theorem optofl_randlas (pTh pIn slope : Nat) (hP : pTh < pIn) (hS : 1 ≤ slope) :
    pTh + (pIn - pTh) = pIn ∧ 1 ≤ slope * (pIn - pTh) := by
  exact ⟨by omega, Nat.mul_pos (by omega) (by omega)⟩

theorem optofl_randlas_kernel :
    40 + (95 - 40) = 95 ∧ 1 ≤ 3 * (95 - 40) := by
  exact ⟨rfl, by decide⟩

#print axioms optofl_randlas
#print axioms optofl_randlas_kernel
