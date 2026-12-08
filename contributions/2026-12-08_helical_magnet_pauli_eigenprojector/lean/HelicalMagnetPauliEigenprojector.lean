/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11243
  Gong, Vishkayi, Autieri & Tagani — Helical Magnet Pauli Eigenprojector Algebra
  (20 theorems, Init-only).
-/

namespace HelicalMagnetPauliEigenprojector

def specGapSq (j g : Int) : Int := j * j + g * g

def relaxRatioSqSlack (j g : Int) : Int := specGapSq j g - j * j

def spinPurityNum (j g : Int) : Int := specGapSq j g + j * j + g * g

theorem hel_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem specGapSq_nonneg (j g : Int) : 0 <= specGapSq j g :=
  Int.add_nonneg (hel_sq_nonneg j) (hel_sq_nonneg g)

theorem specGapSq_ge_jSq (j g : Int) : j * j <= specGapSq j g :=
  Int.le_add_of_nonneg_right (hel_sq_nonneg g)

theorem specGapSq_ge_gSq (j g : Int) : g * g <= specGapSq j g :=
  Int.le_add_of_nonneg_left (hel_sq_nonneg j)

theorem specGapSq_even_j (j g : Int) : specGapSq (-j) g = specGapSq j g := by
  unfold specGapSq
  rw [Int.neg_mul_neg]

theorem specGapSq_even_g (j g : Int) : specGapSq j (-g) = specGapSq j g := by
  unfold specGapSq
  rw [Int.neg_mul_neg]

theorem specGapSq_symm (j g : Int) : specGapSq j g = specGapSq g j :=
  Int.add_comm (j * j) (g * g)

theorem specGapSq_zero_soc (j : Int) : specGapSq j 0 = j * j := by
  unfold specGapSq
  rw [Int.mul_zero, Int.add_zero]

theorem specGapSq_zero_exch (g : Int) : specGapSq 0 g = g * g := by
  unfold specGapSq
  rw [Int.mul_zero, Int.zero_add]

theorem relaxRatioSqSlack_exact (j g : Int) : relaxRatioSqSlack j g = g * g := by
  unfold relaxRatioSqSlack specGapSq
  rw [Int.add_comm (j * j) (g * g), Int.add_sub_cancel]

theorem relaxRatioSqSlack_nonneg (j g : Int) : 0 <= relaxRatioSqSlack j g := by
  rw [relaxRatioSqSlack_exact]
  exact hel_sq_nonneg g

theorem spinPurityNum_exact (j g : Int) : spinPurityNum j g = 2 * specGapSq j g := by
  unfold spinPurityNum specGapSq
  rw [Int.add_assoc (j * j + g * g) (j * j) (g * g), Int.two_mul (j * j + g * g)]

theorem spinPurityNum_nonneg (j g : Int) : 0 <= spinPurityNum j g := by
  rw [spinPurityNum_exact]
  exact Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (specGapSq_nonneg j g)

theorem specGapSq_pos_j {j : Int} (hj : 0 < j) (g : Int) : 0 < specGapSq j g := by
  unfold specGapSq
  have hp : 0 < j * j := Int.mul_pos hj hj
  exact Int.lt_of_lt_of_le hp (Int.le_add_of_nonneg_right (hel_sq_nonneg g))

theorem specGapSq_mono_j {j1 j2 g : Int} (hj0 : 0 <= j1) (hj : j1 <= j2) :
    specGapSq j1 g <= specGapSq j2 g := by
  unfold specGapSq
  exact Int.add_le_add_right (Int.mul_le_mul hj hj hj0 (Int.le_trans hj0 hj)) (g * g)

theorem specGapSq_mono_g {j g1 g2 : Int} (hg0 : 0 <= g1) (hg : g1 <= g2) :
    specGapSq j g1 <= specGapSq j g2 := by
  unfold specGapSq
  exact Int.add_le_add_left (Int.mul_le_mul hg hg hg0 (Int.le_trans hg0 hg)) (j * j)

theorem specGapSq_diff_j_sq (j g : Int) : specGapSq j g - g * g = j * j := by
  unfold specGapSq
  exact Int.add_sub_cancel (j * j) (g * g)

theorem specGapSq_sample : specGapSq 3 4 = 25 := rfl

theorem relaxRatioSqSlack_sample : relaxRatioSqSlack 3 4 = 16 := rfl

theorem spinPurityNum_sample : spinPurityNum 3 4 = 50 := rfl

end HelicalMagnetPauliEigenprojector
