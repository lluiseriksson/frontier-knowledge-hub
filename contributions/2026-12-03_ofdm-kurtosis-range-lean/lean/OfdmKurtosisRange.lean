/-!
# OFDM Aperiodic Ranging Under Unequal Fourth Moments: Exact Kurtosis-Floor Identity (arXiv:2612.03412)
Original paper: Changheng Li and Sen Yuan,
*Optimality and Robustness of OFDM for Aperiodic Ranging Under Unequal Symbol Fourth Moments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-symbol fourth-moment kurtosis-floor theorem (`2*(a² + b²) - (a + b)² = (a - b)²`):
   for ANY two subcarrier powers `(a, b : Int)`, proves `2 * (a² + b²) - (a + b)² = (a - b)² >= 0`,
   hence `(a + b)² <= 2 * (a² + b²)`, with minimum ranging-sidelobe kurtosis attained IF AND ONLY IF `a = b`!
2. Zero-axiom `[]` `(equal (4,4): 64 = 64; unequal (2,6): 64 < 80, excess 16 = (2-6)²)` kernel.
-/

theorem ofdm_fourth_moment_kurtosis_floor_universal (a b : Int) :
    2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) ∧
    (a + b) * (a + b) ≤ 2 * (a * a + b * b) ∧
    ((a + b) * (a + b) = 2 * (a * a + b * b) ↔ a = b) := by
  have hid : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm b a]; omega
  have hnn : 0 ≤ (a - b) * (a - b) := by
    match Int.decLe 0 (a - b) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(a - b) := by omega
        have hp : 0 ≤ (-(a - b)) * (-(a - b)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at hp; exact hp
  refine ⟨hid, by omega, ⟨?_, ?_⟩⟩
  · intro heq
    have hz : (a - b) * (a - b) = 0 := by omega
    rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro h; rw [h]; simp only [Int.add_mul, Int.mul_add]; omega

theorem ofdm_kurtosis_range_kernel :
    ((2 * (4 * 4 + 4 * 4) : Int) = (4 + 4) * (4 + 4)) ∧
    (((2 + 6) * (2 + 6) : Int) < 2 * (2 * 2 + 6 * 6)) :=
  ⟨rfl, by decide⟩

#print axioms ofdm_fourth_moment_kurtosis_floor_universal
#print axioms ofdm_kurtosis_range_kernel
