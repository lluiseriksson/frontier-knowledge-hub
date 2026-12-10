-- SprugnoliArrayHalves.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09989

namespace SprugnoliArrayHalves

def evenPart2 (a b : Int) : Int := a + b

def oddPart2 (a b : Int) : Int := a - b

def mergeEven2 (g1p g1m g2p g2m : Int) : Int := evenPart2 g1p g1m + oddPart2 g2p g2m

def mergeOdd2 (g1p g1m g2p g2m : Int) : Int := oddPart2 g1p g1m + evenPart2 g2p g2m

def horizIdx (n k : Int) : Int := 2 * n - k

def vertIdx (n k : Int) : Int := n - k

theorem evenPart2_reconstruct_add (a b : Int) :
    evenPart2 a b + oddPart2 a b = 2 * a := by
  dsimp [evenPart2, oddPart2]
  rw [Int.sub_eq_add_neg]
  have ha : a + b + (a + -b) = (a + a) + (b + -b) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem oddPart2_reconstruct_sub (a b : Int) :
    evenPart2 a b - oddPart2 a b = 2 * b := by
  dsimp [evenPart2, oddPart2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : a + b + (-a + b) = (a + -a) + (b + b) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem evenPart2_symm (a b : Int) : evenPart2 b a = evenPart2 a b :=
  Int.add_comm b a

theorem oddPart2_antisymm (a b : Int) : oddPart2 b a = -oddPart2 a b := by
  dsimp [oddPart2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem evenPart2_of_even (a : Int) : evenPart2 a a = 2 * a := by
  dsimp [evenPart2]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem oddPart2_of_even (a : Int) : oddPart2 a a = 0 :=
  Int.sub_self a

theorem evenPart2_of_odd (a : Int) : evenPart2 a (-a) = 0 :=
  Int.add_right_neg a

theorem oddPart2_of_odd (a : Int) : oddPart2 a (-a) = 2 * a := by
  dsimp [oddPart2]
  rw [Int.sub_eq_add_neg, Int.neg_neg]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem merge_sum_identity (g1p g1m g2p g2m : Int) :
    mergeEven2 g1p g1m g2p g2m + mergeOdd2 g1p g1m g2p g2m = 2 * g1p + 2 * g2p := by
  dsimp [mergeEven2, mergeOdd2]
  have ha : evenPart2 g1p g1m + oddPart2 g2p g2m + (oddPart2 g1p g1m + evenPart2 g2p g2m) =
      (evenPart2 g1p g1m + oddPart2 g1p g1m) + (evenPart2 g2p g2m + oddPart2 g2p g2m) := by ac_rfl
  rw [ha, evenPart2_reconstruct_add, evenPart2_reconstruct_add]

theorem merge_diff_identity (g1p g1m g2p g2m : Int) :
    mergeEven2 g1p g1m g2p g2m - mergeOdd2 g1p g1m g2p g2m = 2 * g1m - 2 * g2m := by
  dsimp [mergeEven2, mergeOdd2, evenPart2, oddPart2]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_add, Int.neg_neg, Int.neg_add]
  have hsplit : g1p + g1m + (g2p + -g2m) + (-g1p + g1m + (-g2p + -g2m)) =
      (g1p + -g1p) + (g2p + -g2p) + (g1m + g1m) + (-g2m + -g2m) := by ac_rfl
  rw [hsplit, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]
  have htwo : (2 : Int) = 1 + 1 := rfl
  simp only [htwo, Int.add_mul, Int.one_mul, Int.neg_add]

theorem mergeEven_when_equal_series (gp gm : Int) :
    mergeEven2 gp gm gp gm = 2 * gp := by
  dsimp [mergeEven2, evenPart2, oddPart2]
  rw [Int.sub_eq_add_neg]
  have ha : gp + gm + (gp + -gm) = (gp + gp) + (gm + -gm) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem mergeOdd_when_equal_series (gp gm : Int) :
    mergeOdd2 gp gm gp gm = 2 * gp := by
  dsimp [mergeOdd2, evenPart2, oddPart2]
  rw [Int.sub_eq_add_neg]
  have ha : gp + -gm + (gp + gm) = (gp + gp) + (-gm + gm) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_zero]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem sprugnoli_vertical_even_column_match (n k : Int) :
    vertIdx n (2 * k) = n - 2 * k := rfl

theorem horizIdx_diagonal (n : Int) : horizIdx n n = n := by
  dsimp [horizIdx]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul, Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem horizIdx_k0 (n : Int) : horizIdx n 0 = 2 * n :=
  Int.sub_zero (2 * n)

theorem vertIdx_k0 (n : Int) : vertIdx n 0 = n :=
  Int.sub_zero n

theorem vertIdx_nonneg (n k : Int) (h : k <= n) : 0 <= vertIdx n k :=
  Int.sub_nonneg.mpr h

theorem horizIdx_step_n (n k : Int) :
    horizIdx (n + 1) k = horizIdx n k + 2 := by
  dsimp [horizIdx]
  rw [Int.mul_add, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem sprugnoli_subindex_diagonal (n k : Int) :
    2 * (n + k) - (n + 2 * k) = n := by
  rw [Int.mul_add, Int.sub_eq_add_neg, Int.neg_add]
  have ha : 2 * n + 2 * k + (-n + -(2 * k)) = (2 * n + -n) + (2 * k + -(2 * k)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem catalan_riordan_convolution_3 : 1 * 5 + 1 * 2 + 2 * 1 + 5 * 1 = (14 : Int) := rfl

end SprugnoliArrayHalves
