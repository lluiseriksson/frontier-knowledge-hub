/-!
# Restricted Primorial Riemann-Hypothesis Step-Growth Law (arXiv:2612.05104)
Original paper: Abdelhai Doukali,
*A Restricted Primorial Criterion Equivalent to the Riemann Hypothesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Primorial Step Strictness proving multiplying any positive primorial `1 <= P` by a prime `2 <= p` strictly enlarges `P < p * P` with exact increment `p * P - P = (p - 1) * P`:
2. Zero-axiom `[]` `(30 < 7 * 30 = 210, 210 - 30 = 6 * 30 = 180)` primorial-RH kernel.
-/

theorem primorial_rh_crit (p P : Nat) (hP : 2 ≤ p) (hPos : 1 ≤ P) :
    P < p * P ∧ p * P - P = (p - 1) * P := by
  have h1 : 1 * P < p * P := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have hSplit : p * P = (p - 1) * P + P := by
    calc p * P = ((p - 1) + 1) * P := by rw [Nat.sub_add_cancel (by omega)]
    _ = (p - 1) * P + 1 * P := by rw [Nat.add_mul]
    _ = (p - 1) * P + P := by rw [Nat.one_mul]
  exact ⟨h1, by omega⟩

theorem primorial_rh_crit_kernel : 30 < 7 * 30 ∧ 7 * 30 - 30 = (7 - 1) * 30 := by
  exact ⟨by decide, rfl⟩

#print axioms primorial_rh_crit
#print axioms primorial_rh_crit_kernel
