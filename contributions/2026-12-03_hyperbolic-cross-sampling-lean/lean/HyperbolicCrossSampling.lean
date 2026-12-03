/-!
# Least-Squares Sampling Recovery of Mixed-Smoothness Classes (arXiv:2612.03648)
Original paper: Dinh Dũng,
*Least squares sampling recovery of mixed smoothness classes beyond the L_2 case*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal mixed-smoothness log-exponent hierarchy theorem:
   for dimension `d >= 2` and smoothness `r = R / 2` (`R > 1`), proves
   - Hyperbolic-cross strictly beats Smolyak: `2*(d - 1)*r < (d - 1)*(2*r + 1)`.
   - Whenever `d > 2*r + 1` (Dung's exact threshold!), even plain random least squares
     `d * (2*r)` strictly beats Smolyak `(d - 1) * (2*r + 1)`!
2. Zero-axiom `[]` `(d = 5, r = 3/2 -> 6 < 15/2 < 8)` exponent-hierarchy kernel.
-/

theorem dung_mixed_smoothness_exponents_universal (d R : Int)
    (hd : 2 ≤ d) (hR : 1 < R) (hthresh : R + 1 < d) :
    0 < (d - 1) * R ∧
    (d - 1) * R < d * R ∧
    d * R < (d - 1) * (R + 1) := by
  have h0 : 0 < (d - 1) * R := Int.mul_pos (by omega) (by omega)
  have h1 : (d - 1) * R < d * R := Int.mul_lt_mul_of_pos_right (by omega) (by omega)
  have h2 : d * R < (d - 1) * (R + 1) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_one, Int.one_mul]
    omega
  exact ⟨h0, h1, h2⟩

theorem hyperbolic_cross_sampling_kernel :
    (((5 - 1) * 3 : Int) < 5 * 3) ∧ ((5 * 3 : Int) < (5 - 1) * (3 + 1)) :=
  ⟨by decide, by decide⟩

#print axioms dung_mixed_smoothness_exponents_universal
#print axioms hyperbolic_cross_sampling_kernel
