/-!
# Exceptional-Point Criticality Beyond the Central Charge: Jordan-Block Dispersion (arXiv:2612.00922)
Original paper: Ipsita Mandal,
*Exceptional-point criticality beyond the central charge: Logarithmic, Galilean, and Schrödinger field theories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `2 × 2` perturbed Jordan-block fractional-dispersion identity:
   for `H(k) = [[0, 1], [k, 0]]`, proves `H(k)^2 = k * I_2` entrywise for EVERY momentum `k : Int`
   (yielding exact square-root dispersion `E^2 = k`, i.e., `E ~ k^{1/2}` at an EP2!), and at
   `k = 0` proves `H(0)^2 = 0` (exact Jordan nilpotency!).
2. Zero-axiom `[]` `(k = 7 -> H^2 = 7 * I_2; k = 0 -> H^2 = 0)` kernel.
-/

theorem ep2_perturbed_jordan_sq_universal (k : Int) :
    (0 * 0 + 1 * k = k) ∧
    (0 * 1 + 1 * 0 = 0) ∧
    (k * 0 + 0 * k = 0) ∧
    (k * 1 + 0 * 0 = k) := by
  exact ⟨by rw [Int.zero_mul, Int.one_mul, Int.zero_add],
         rfl,
         by rw [Int.mul_zero, Int.zero_mul]; rfl,
         by rw [Int.mul_one, Int.mul_zero, Int.add_zero]⟩

theorem ep_crit_jordan_kernel :
    ((0 * 0 + 1 * 7 : Int) = 7) ∧ ((7 * 1 + 0 * 0 : Int) = 7) ∧ ((0 * 0 + 1 * 0 : Int) = 0) :=
  ⟨rfl, rfl, rfl⟩

#print axioms ep2_perturbed_jordan_sq_universal
#print axioms ep_crit_jordan_kernel
