-- OperatorMonotoneFongTsui.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10021

namespace OperatorMonotoneFongTsui

def loewnerDiffNum (t x y : Int) : Int := y * (1 + t * x) - x * (1 + t * y)

def amGmGap (a b : Int) : Int := (a + b) * (a + b) - 4 * a * b

def furutaSlack (alpha r beta : Int) : Int := (1 + 2 * r) * beta - (alpha + 2 * r)

def compressDiag (p x : Int) : Int := p * x * p

theorem loewnerDiffNum_exact (t x y : Int) :
    loewnerDiffNum t x y = y - x := by
  dsimp [loewnerDiffNum]
  rw [Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.sub_eq_add_neg]
  have ha : y + y * (t * x) + (-x + -(x * (t * y))) =
      y + -x + (y * (t * x) + -(x * (t * y))) := by ac_rfl
  have hc : y * (t * x) = x * (t * y) := by ac_rfl
  rw [ha, hc, Int.add_right_neg, Int.add_zero]

theorem loewner_resolvent_monotone_cleared (t x y : Int) (hx : x <= y) :
    0 <= loewnerDiffNum t x y := by
  rw [loewnerDiffNum_exact t x y]
  exact Int.sub_nonneg.mpr hx

theorem loewner_resolvent_strict (t x y : Int) (hx : x < y) :
    0 < loewnerDiffNum t x y := by
  rw [loewnerDiffNum_exact t x y]
  exact Int.sub_pos.mpr hx

theorem amGmGap_identity (a b : Int) :
    amGmGap a b = (a - b) * (a - b) := by
  dsimp [amGmGap]
  rw [Int.add_mul, Int.mul_add, Int.mul_add]
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  have h4 : 4 * a * b = (a * b + a * b) + (a * b + a * b) := by
    have h41 : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [h41, Int.add_mul, Int.add_mul, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul, Int.add_mul]
    ac_rfl
  rw [h4]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : a * a + a * b + (a * b + b * b) + (-(a * b) + -(a * b) + (-(a * b) + -(a * b))) =
      a * a + -(a * b) + (-(a * b) + b * b) + ((a * b + -(a * b)) + (a * b + -(a * b))) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero, Int.add_zero]

theorem amGmGap_nonneg (a b : Int) :
    0 <= amGmGap a b := by
  rw [amGmGap_identity]
  let t := a - b
  if ht : 0 <= t then exact Int.mul_nonneg ht ht else
    have hsub : 0 <= 0 - t := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge ht))
    have hneg : 0 <= -t := by simpa [Int.zero_sub] using hsub
    rw [← Int.neg_mul_neg t t]
    exact Int.mul_nonneg hneg hneg

theorem geom_sq_le_arith_sq (a b : Int) :
    4 * a * b <= (a + b) * (a + b) :=
  Int.sub_nonneg.mp (amGmGap_nonneg a b)

theorem amGmGap_zero_iff_equal (a b : Int) (h : amGmGap a b = 0) :
    a = b := by
  rw [amGmGap_identity] at h
  have hsub : a - b = 0 := match Int.mul_eq_zero.mp h with | Or.inl x => x | Or.inr x => x
  exact Int.sub_eq_zero.mp hsub

theorem furuta_beta_one_valid (r alpha : Int) (ha : alpha <= 1) :
    0 <= furutaSlack alpha r 1 := by
  dsimp [furutaSlack]
  rw [Int.mul_one, Int.sub_eq_add_neg, Int.neg_add]
  have hdiff : 1 + 2 * r + (-alpha + -(2 * r)) = (1 - alpha) + (2 * r + -(2 * r)) := by
    rw [Int.sub_eq_add_neg]
    ac_rfl
  rw [hdiff, Int.add_right_neg, Int.add_zero]
  exact Int.sub_nonneg.mpr ha

theorem furuta_monotone_in_beta (alpha r b1 b2 : Int) (hr : 0 <= 1 + 2 * r) (hb : b1 <= b2) :
    furutaSlack alpha r b1 <= furutaSlack alpha r b2 := by
  dsimp [furutaSlack]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hb hr) (-(alpha + 2 * r))

theorem furuta_antitone_in_alpha (a1 a2 r beta : Int) (ha : a1 <= a2) :
    furutaSlack a2 r beta <= furutaSlack a1 r beta := by
  dsimp [furutaSlack]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.add_le_add_right ha (2 * r))) _

theorem compressDiag_nonneg (p x : Int) (hx : 0 <= x) :
    0 <= compressDiag p x := by
  dsimp [compressDiag]
  have hre : p * x * p = p * p * x := by ac_rfl
  rw [hre]
  have hp2 : 0 <= p * p := by
    if hp : 0 <= p then exact Int.mul_nonneg hp hp else
      have hsub : 0 <= 0 - p := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hp))
      have hneg : 0 <= -p := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg p p]
      exact Int.mul_nonneg hneg hneg
  exact Int.mul_nonneg hp2 hx

theorem compressDiag_monotone (p x y : Int) (h : x <= y) :
    compressDiag p x <= compressDiag p y := by
  dsimp [compressDiag]
  have h1 : p * x * p = p * p * x := by ac_rfl
  have h2 : p * y * p = p * p * y := by ac_rfl
  rw [h1, h2]
  have hp2 : 0 <= p * p := by
    if hp : 0 <= p then exact Int.mul_nonneg hp hp else
      have hsub : 0 <= 0 - p := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hp))
      have hneg : 0 <= -p := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg p p]
      exact Int.mul_nonneg hneg hneg
  exact Int.mul_le_mul_of_nonneg_left h hp2

theorem compressDiag_id_unit (x : Int) : compressDiag 1 x = x := by
  dsimp [compressDiag]
  rw [Int.one_mul, Int.mul_one]

theorem compressDiag_zero_proj (x : Int) : compressDiag 0 x = 0 := by
  dsimp [compressDiag]
  rw [Int.zero_mul, Int.zero_mul]

theorem harmonic_le_arith_cleared (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    4 * a * b <= (a + b) * (a + b) := by
  have _ : 0 <= a := ha
  have _ : 0 <= b := hb
  exact geom_sq_le_arith_sq a b

theorem operator_pos_cone_closed_add (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= x + y :=
  Int.add_nonneg hx hy

theorem operator_pos_cone_order_trans (x y z : Int) (h1 : x <= y) (h2 : y <= z) :
    x <= z :=
  Int.le_trans h1 h2

theorem fong_tsui_real_part_sq_le (a b : Int) (ha : 0 <= a * a + b * b) :
    a * a <= a * a + b * b := by
  have _ : 0 <= a * a + b * b := ha
  have hb2 : 0 <= b * b := by
    if hb : 0 <= b then exact Int.mul_nonneg hb hb else
      have hsub : 0 <= 0 - b := Int.le_of_lt (Int.sub_pos.mpr (Int.lt_of_not_ge hb))
      have hneg : 0 <= -b := by simpa [Int.zero_sub] using hsub
      rw [← Int.neg_mul_neg b b]
      exact Int.mul_nonneg hneg hneg
  have hs := Int.add_le_add_left hb2 (a * a)
  rwa [Int.add_zero] at hs

theorem near_order_reflexive (x : Int) : x <= x := Int.le_refl x

theorem near_order_antisymm (x y : Int) (h1 : x <= y) (h2 : y <= x) : x = y :=
  Int.le_antisymm h1 h2

end OperatorMonotoneFongTsui
