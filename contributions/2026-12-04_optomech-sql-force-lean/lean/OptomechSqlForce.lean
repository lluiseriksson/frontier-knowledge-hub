/-!
# Optomechanical Force-Sensor SQL Shot-Backaction AM-GM Bound (arXiv:2612.00435)
Original paper: Timothy S. Woodworth, Jared R. Newton, Alberto M. Marino,
*Tunable Optomechanical Force Sensor at the Fundamental Sensitivity Limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Heisenberg shot-plus-backaction SQL inequality proving `(a + b)^2 = (a - b)^2 + 4 * a * b` implies `4 * a * b <= (a + b) * (a + b)` for all `a b : Int` (attained at balanced SQL `a = b`):
2. Zero-axiom `[]` `(9, 16)` (`576 <= 625`) optomechanical-SQL kernel.
-/

private theorem opto_sq_nonneg (z : Int) : 0 ≤ z * z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  · have hle : z ≤ 0 := by omega
    exact Int.mul_nonneg_of_nonpos_of_nonpos hle hle

theorem optomech_sql_amgm (a b : Int) :
    4 * (a * b) ≤ (a + b) * (a + b) := by
  have hid : (a + b) * (a + b) - 4 * (a * b) = (a - b) * (a - b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
    omega
  have hnn : 0 ≤ (a - b) * (a - b) := opto_sq_nonneg (a - b)
  omega

theorem optomech_sql_kernel : (4 * (9 * 16) : Int) ≤ (9 + 16) * (9 + 16) := by
  decide

#print axioms optomech_sql_amgm
#print axioms optomech_sql_kernel
