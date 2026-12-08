/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11179
  Martins et al. — Recurrence Microstate Group T_N Reflection Involution & Threshold Indicator
  (20 theorems, Init-only).
-/

namespace RecurrenceMicrostateReflectionGroup

def revPerm (n i : Int) : Int := n + 1 - i

def recInd (eps2 d2 : Int) : Int := if d2 <= eps2 then 1 else 0

theorem revPerm_invol (n i : Int) : revPerm n (revPerm n i) = i := by
  unfold revPerm
  rw [@Int.sub_eq_add_neg (n + 1) (n + 1 - i), @Int.neg_sub (n + 1) i, @Int.sub_eq_add_neg i (n + 1)]
  rw [Int.add_comm i (-(n + 1)), <- Int.add_assoc (n + 1) (-(n + 1)) i, Int.add_right_neg, Int.zero_add]

theorem revPerm_sum (n i : Int) : i + revPerm n i = n + 1 := by
  unfold revPerm
  rw [Int.add_comm i (n + 1 - i), Int.sub_add_cancel]

theorem revPerm_first (n : Int) : revPerm n 1 = n := by
  unfold revPerm
  exact Int.add_sub_cancel n 1

theorem revPerm_last (n : Int) : revPerm n n = 1 := by
  unfold revPerm
  rw [Int.add_comm n 1, Int.add_sub_cancel]

theorem revPerm_inj {n i j : Int} (h : revPerm n i = revPerm n j) : i = j := by
  have h2 : revPerm n (revPerm n i) = revPerm n (revPerm n j) := by rw [h]
  rw [revPerm_invol, revPerm_invol] at h2
  exact h2

theorem revPerm_anti {n i j : Int} (hij : i <= j) : revPerm n j <= revPerm n i := by
  unfold revPerm
  exact Int.sub_le_sub_left hij (n + 1)

theorem revPerm_range_lo {n i : Int} (hi : i <= n) : 1 <= revPerm n i := by
  unfold revPerm
  rw [Int.add_comm n 1]
  have h1 := Int.sub_le_sub_left hi (1 + n)
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem revPerm_range_hi {n i : Int} (hi : 1 <= i) : revPerm n i <= n := by
  unfold revPerm
  have h1 := Int.sub_le_sub_left hi (n + 1)
  rw [Int.add_sub_cancel] at h1
  exact h1

theorem revPerm_step_n (n i : Int) : revPerm (n + 1) i = revPerm n i + 1 := by
  unfold revPerm
  rw [@Int.sub_eq_add_neg (n + 1 + 1) i, Int.add_assoc (n + 1) 1 (-i), Int.add_comm 1 (-i)]
  rw [<- Int.add_assoc (n + 1) (-i) 1, <- @Int.sub_eq_add_neg (n + 1) i]

theorem revPerm_step_i (n i : Int) : revPerm n (i + 1) = revPerm n i - 1 := by
  unfold revPerm
  rw [@Int.sub_eq_add_neg (n + 1) (i + 1), @Int.neg_add i 1, <- Int.add_assoc (n + 1) (-i) (-1)]
  rw [<- @Int.sub_eq_add_neg (n + 1) i, <- @Int.sub_eq_add_neg (n + 1 - i) 1]

theorem revPerm_midpoint (m : Int) : revPerm (2 * m - 1) m = m := by
  unfold revPerm
  rw [Int.sub_add_cancel, Int.two_mul m, Int.add_sub_cancel]

theorem recInd_diag {eps2 : Int} (he : 0 <= eps2) : recInd eps2 0 = 1 := by
  unfold recInd
  exact ite_eq_left he

theorem recInd_out {eps2 d2 : Int} (hd : ¬ d2 <= eps2) : recInd eps2 d2 = 0 := by
  unfold recInd
  exact ite_eq_right hd

theorem recInd_nonneg (eps2 d2 : Int) : 0 <= recInd eps2 d2 := by
  unfold recInd
  match Int.decLe d2 eps2 with
  | isTrue h => rw [ite_eq_left h]; exact by decide
  | isFalse h => rw [ite_eq_right h]; exact by decide

theorem recInd_le_one (eps2 d2 : Int) : recInd eps2 d2 <= 1 := by
  unfold recInd
  match Int.decLe d2 eps2 with
  | isTrue h => rw [ite_eq_left h]; exact by decide
  | isFalse h => rw [ite_eq_right h]; exact by decide

theorem recInd_mono_eps {e1 e2 d2 : Int} (he : e1 <= e2) : recInd e1 d2 <= recInd e2 d2 := by
  unfold recInd
  match Int.decLe d2 e1, Int.decLe d2 e2 with
  | isTrue h1, isTrue h2 => rw [ite_eq_left h1, ite_eq_left h2]; exact Int.le_refl 1
  | isTrue h1, isFalse h2 => exact absurd (Int.le_trans h1 he) h2
  | isFalse h1, isTrue h2 => rw [ite_eq_right h1, ite_eq_left h2]; exact by decide
  | isFalse h1, isFalse h2 => rw [ite_eq_right h1, ite_eq_right h2]; exact Int.le_refl 0

theorem recInd_anti_dist {eps2 d1 d2 : Int} (hd : d1 <= d2) : recInd eps2 d2 <= recInd eps2 d1 := by
  unfold recInd
  match Int.decLe d2 eps2, Int.decLe d1 eps2 with
  | isTrue h2, isTrue h1 => rw [ite_eq_left h2, ite_eq_left h1]; exact Int.le_refl 1
  | isTrue h2, isFalse h1 => exact absurd (Int.le_trans hd h2) h1
  | isFalse h2, isTrue h1 => rw [ite_eq_right h2, ite_eq_left h1]; exact by decide
  | isFalse h2, isFalse h1 => rw [ite_eq_right h2, ite_eq_right h1]; exact Int.le_refl 0

theorem revPerm_sample : revPerm 5 1 = 5 := rfl

theorem revPerm_mid_sample : revPerm 5 3 = 3 := rfl

theorem recInd_sample : recInd 4 3 = 1 := rfl

end RecurrenceMicrostateReflectionGroup
