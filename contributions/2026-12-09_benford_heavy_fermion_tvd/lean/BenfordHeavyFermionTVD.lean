-- BenfordHeavyFermionTVD.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09985

namespace BenfordHeavyFermionTVD

def absInt (x : Int) : Int := if 0 <= x then x else -x

def tvd3Cleared (p1 p2 p3 b1 b2 b3 : Int) : Int :=
  absInt (p1 - b1) + absInt (p2 - b2) + absInt (p3 - b3)

def gammaProd (m kF : Int) : Int := m * kF

def quantHalfErrBound (delta twoErr : Int) : Prop := twoErr <= delta

theorem absInt_nonneg (x : Int) : 0 <= absInt x := by
  dsimp [absInt]
  split
  · next h => exact h
  · next h =>
    have hp : 0 < 0 - x := Int.sub_pos.mpr (Int.lt_of_not_ge h)
    rw [Int.zero_sub] at hp
    exact Int.le_of_lt hp

theorem absInt_zero : absInt 0 = 0 := rfl

theorem absInt_neg (x : Int) : absInt (-x) = absInt x := by
  dsimp [absInt]
  split <;> split
  · next h1 h2 =>
    have hn := Int.neg_le_neg h1
    rw [Int.neg_neg, Int.neg_zero] at hn
    rw [Int.le_antisymm hn h2]
    decide
  · rfl
  · exact Int.neg_neg x
  · next h1 h2 =>
    have hp : 0 < 0 - x := Int.sub_pos.mpr (Int.lt_of_not_ge h2)
    rw [Int.zero_sub] at hp
    exact False.elim (h1 (Int.le_of_lt hp))

theorem absInt_triangle (a b : Int) :
    absInt (a + b) <= absInt a + absInt b := by
  have le_neg : ∀ t : Int, ¬ (0 <= t) -> t <= -t := fun t ht => by
    have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
    rw [Int.zero_sub] at hp
    exact Int.le_trans (Int.le_of_lt (Int.lt_of_not_ge ht)) (Int.le_of_lt hp)
  have neg_le : ∀ t : Int, 0 <= t -> -t <= t := fun t ht =>
    Int.le_trans (Int.neg_nonpos_of_nonneg ht) ht
  dsimp [absInt]
  split <;> split <;> split
  · exact Int.le_refl _
  · next _ _ hb => exact Int.add_le_add_left (le_neg b hb) a
  · next _ ha _ => exact Int.add_le_add_right (le_neg a ha) b
  · next hab ha hb => exact False.elim (Int.not_lt.mpr hab (Int.add_lt_add (Int.lt_of_not_ge ha) (Int.lt_of_not_ge hb)))
  · next hab ha hb => exact False.elim (hab (Int.add_nonneg ha hb))
  · next _ ha _ => rw [Int.neg_add]; exact Int.add_le_add_right (neg_le a ha) (-b)
  · next _ _ hb => rw [Int.neg_add]; exact Int.add_le_add_left (neg_le b hb) (-a)
  · rw [Int.neg_add]; exact Int.le_refl _

theorem tvd3Cleared_nonneg (p1 p2 p3 b1 b2 b3 : Int) :
    0 <= tvd3Cleared p1 p2 p3 b1 b2 b3 := by
  dsimp [tvd3Cleared]
  exact Int.add_nonneg (Int.add_nonneg (absInt_nonneg _) (absInt_nonneg _)) (absInt_nonneg _)

theorem tvd3Cleared_self (p1 p2 p3 : Int) :
    tvd3Cleared p1 p2 p3 p1 p2 p3 = 0 := by
  dsimp [tvd3Cleared]
  rw [Int.sub_self, Int.sub_self, Int.sub_self]
  decide

theorem tvd3Cleared_symm (p1 p2 p3 b1 b2 b3 : Int) :
    tvd3Cleared b1 b2 b3 p1 p2 p3 = tvd3Cleared p1 p2 p3 b1 b2 b3 := by
  dsimp [tvd3Cleared]
  have flip : ∀ x y : Int, y - x = -(x - y) := fun x y => by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [flip p1 b1, flip p2 b2, flip p3 b3, absInt_neg, absInt_neg, absInt_neg]

theorem tvd3Cleared_triangle (p1 p2 p3 q1 q2 q3 b1 b2 b3 : Int) :
    tvd3Cleared p1 p2 p3 b1 b2 b3 <=
      tvd3Cleared p1 p2 p3 q1 q2 q3 + tvd3Cleared q1 q2 q3 b1 b2 b3 := by
  dsimp [tvd3Cleared]
  have h1 : p1 - b1 = (p1 - q1) + (q1 - b1) := by
    simp only [Int.sub_eq_add_neg]
    have ha : p1 + -q1 + (q1 + -b1) = (-q1 + q1) + (p1 + -b1) := by ac_rfl
    rw [ha, Int.add_left_neg, Int.zero_add]
  have h2 : p2 - b2 = (p2 - q2) + (q2 - b2) := by
    simp only [Int.sub_eq_add_neg]
    have ha : p2 + -q2 + (q2 + -b2) = (-q2 + q2) + (p2 + -b2) := by ac_rfl
    rw [ha, Int.add_left_neg, Int.zero_add]
  have h3 : p3 - b3 = (p3 - q3) + (q3 - b3) := by
    simp only [Int.sub_eq_add_neg]
    have ha : p3 + -q3 + (q3 + -b3) = (-q3 + q3) + (p3 + -b3) := by ac_rfl
    rw [ha, Int.add_left_neg, Int.zero_add]
  have t1 : absInt (p1 - b1) <= absInt (p1 - q1) + absInt (q1 - b1) := by
    rw [h1]; exact absInt_triangle (p1 - q1) (q1 - b1)
  have t2 : absInt (p2 - b2) <= absInt (p2 - q2) + absInt (q2 - b2) := by
    rw [h2]; exact absInt_triangle (p2 - q2) (q2 - b2)
  have t3 : absInt (p3 - b3) <= absInt (p3 - q3) + absInt (q3 - b3) := by
    rw [h3]; exact absInt_triangle (p3 - q3) (q3 - b3)
  have hsum := Int.add_le_add (Int.add_le_add t1 t2) t3
  have hre : absInt (p1 - q1) + absInt (q1 - b1) + (absInt (p2 - q2) + absInt (q2 - b2)) +
      (absInt (p3 - q3) + absInt (q3 - b3)) =
      absInt (p1 - q1) + absInt (p2 - q2) + absInt (p3 - q3) +
      (absInt (q1 - b1) + absInt (q2 - b2) + absInt (q3 - b3)) := by ac_rfl
  rw [hre] at hsum
  exact hsum

theorem tvd_diff_le_triangle (p1 p2 p3 q1 q2 q3 b1 b2 b3 : Int) :
    tvd3Cleared p1 p2 p3 b1 b2 b3 - tvd3Cleared q1 q2 q3 b1 b2 b3 <=
      tvd3Cleared p1 p2 p3 q1 q2 q3 := by
  have ht := tvd3Cleared_triangle p1 p2 p3 q1 q2 q3 b1 b2 b3
  have ha := Int.add_le_add_right ht (-tvd3Cleared q1 q2 q3 b1 b2 b3)
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem benford_telescope_prod_2_to_10 :
    2 * 3 * 4 * 5 * 6 * 7 * 8 * 9 * 10 = 10 * (1 * 2 * 3 * 4 * 5 * 6 * 7 * 8 * 9) := by
  decide

theorem benford_factor_gt_one (d : Int) :
    d < d + 1 := by
  have hs : (0 : Int) < 1 := by decide
  simpa [Int.add_zero] using Int.add_lt_add_left hs d

theorem benford_digit_gap_strict (d1 d2 : Int) (hd : d1 < d2) :
    0 < d2 - d1 :=
  Int.sub_pos.mpr hd

theorem gammaProd_bilinear_m (m1 m2 kF : Int) :
    gammaProd (m1 + m2) kF = gammaProd m1 kF + gammaProd m2 kF :=
  Int.add_mul m1 m2 kF

theorem gammaProd_bilinear_k (m k1 k2 : Int) :
    gammaProd m (k1 + k2) = gammaProd m k1 + gammaProd m k2 :=
  Int.mul_add m k1 k2

theorem gammaProd_nonneg (m kF : Int) (hm : 0 <= m) (hk : 0 <= kF) :
    0 <= gammaProd m kF :=
  Int.mul_nonneg hm hk

theorem gammaProd_scale_invariant (m kF s : Int) :
    gammaProd (s * m) kF = s * gammaProd m kF :=
  Int.mul_assoc s m kF

theorem quantHalfErrBound_monotone (d1 d2 e : Int) (hd : d1 <= d2) (hb : quantHalfErrBound d1 e) :
    quantHalfErrBound d2 e :=
  Int.le_trans hb hd

theorem quantHalfErrBound_zero (d : Int) (hd : 0 <= d) :
    quantHalfErrBound d 0 :=
  hd

theorem tvd_simplex_sum_upper (u v : Int) (hv : 0 <= v) (hs : u + v <= 2) :
    u <= 2 := by
  have ha := Int.add_le_add_left hv u
  rw [Int.add_zero] at ha
  exact Int.le_trans ha hs

theorem tvd3Cleared_perm12 (p1 p2 p3 b1 b2 b3 : Int) :
    tvd3Cleared p2 p1 p3 b2 b1 b3 = tvd3Cleared p1 p2 p3 b1 b2 b3 := by
  dsimp [tvd3Cleared]
  ac_rfl

end BenfordHeavyFermionTVD
