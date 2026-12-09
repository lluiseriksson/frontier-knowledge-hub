/-
  arXiv:2612.10663 — Asymmetric Temporal Modulation Distillation for IR Small Target Detection
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AsymmetricTemporalHinge

def posHinge (x : Int) : Int := max 0 x
def fgDiff (qt qs : Int) : Int := posHinge (qt - qs)
def bgDiff (qt qs : Int) : Int := posHinge (qs - qt)
def studentLoss (lGt lMod lam lPred : Int) : Int := lGt + lMod + lam * lPred

theorem pos_hinge_nonneg (x : Int) : 0 <= posHinge x := Int.le_max_left 0 x

theorem pos_hinge_ge_arg (x : Int) : x <= posHinge x := Int.le_max_right 0 x

theorem pos_sub_neg_hinge_id (x : Int) : posHinge x - posHinge (-x) = x := by
  unfold posHinge
  rcases Int.le_total 0 x with hx | hx
  · have hnx : -x <= 0 := Int.neg_nonpos_of_nonneg hx
    rw [Int.max_eq_right hx, Int.max_eq_left hnx]
    have hs : x - 0 = x + -(0 : Int) := Int.sub_eq_add_neg
    have h0 : -(0 : Int) = 0 := rfl
    rw [hs, h0, Int.add_zero]
  · have hnx : 0 <= -x := Int.neg_nonneg.mpr hx
    rw [Int.max_eq_left hx, Int.max_eq_right hnx]
    have hs : 0 - -x = 0 + -(-x) := Int.sub_eq_add_neg
    rw [hs, Int.neg_neg, Int.zero_add]

theorem pos_neg_hinge_orthog (x : Int) : posHinge x * posHinge (-x) = 0 := by
  unfold posHinge
  rcases Int.le_total 0 x with hx | hx
  · have hnx : -x <= 0 := Int.neg_nonpos_of_nonneg hx
    rw [Int.max_eq_left hnx, Int.mul_zero]
  · rw [Int.max_eq_left hx, Int.zero_mul]

theorem fg_bg_swap_symm (qt qs : Int) : fgDiff qt qs = bgDiff qs qt := rfl

theorem fg_sub_bg_exact (qt qs : Int) : fgDiff qt qs - bgDiff qt qs = qt - qs := by
  unfold fgDiff bgDiff
  have hneg : qs - qt = -(qt - qs) := (Int.neg_sub qt qs).symm
  rw [hneg]
  exact pos_sub_neg_hinge_id (qt - qs)

theorem fg_plus_bg_nonneg (qt qs : Int) : 0 <= fgDiff qt qs + bgDiff qt qs :=
  Int.add_nonneg (pos_hinge_nonneg _) (pos_hinge_nonneg _)

theorem fg_exact_match_zero (q : Int) : fgDiff q q = 0 := by
  unfold fgDiff posHinge
  rw [Int.sub_self q]
  rfl

theorem fg_monotone_target {qt1 qt2 qs : Int} (h : qt1 <= qt2) :
    fgDiff qt1 qs <= fgDiff qt2 qs := by
  unfold fgDiff posHinge
  have hd : qt1 - qs <= qt2 - qs := by
    have ha : qt1 - qs = qt1 + -qs := Int.sub_eq_add_neg
    have hb : qt2 - qs = qt2 + -qs := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_right h (-qs)
  exact Int.max_le.mpr ⟨Int.le_max_left 0 (qt2 - qs), Int.le_trans hd (Int.le_max_right 0 (qt2 - qs))⟩

theorem bg_antitone_target {qt1 qt2 qs : Int} (h : qt1 <= qt2) :
    bgDiff qt2 qs <= bgDiff qt1 qs := by
  unfold bgDiff posHinge
  have hd : qs - qt2 <= qs - qt1 := by
    have ha : qs - qt2 = qs + -qt2 := Int.sub_eq_add_neg
    have hb : qs - qt1 = qs + -qt1 := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg h) qs
  exact Int.max_le.mpr ⟨Int.le_max_left 0 (qs - qt1), Int.le_trans hd (Int.le_max_right 0 (qs - qt1))⟩

theorem hinge_sq_nonneg (x : Int) : 0 <= posHinge x * posHinge x :=
  Int.mul_nonneg (pos_hinge_nonneg x) (pos_hinge_nonneg x)

theorem student_loss_nonneg {g m lam p : Int}
    (hg : 0 <= g) (hm : 0 <= m) (hl : 0 <= lam) (hp : 0 <= p) :
    0 <= studentLoss g m lam p := by
  unfold studentLoss
  exact Int.add_nonneg (Int.add_nonneg hg hm) (Int.mul_nonneg hl hp)

theorem student_loss_ge_gt {g m lam p : Int} (hm : 0 <= m) (hl : 0 <= lam) (hp : 0 <= p) :
    g <= studentLoss g m lam p := by
  unfold studentLoss
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg hm (Int.mul_nonneg hl hp))

theorem student_loss_ge_mod {g m lam p : Int} (hg : 0 <= g) (hl : 0 <= lam) (hp : 0 <= p) :
    m <= studentLoss g m lam p := by
  unfold studentLoss
  exact Int.le_trans (Int.le_add_of_nonneg_left hg) (Int.le_add_of_nonneg_right (Int.mul_nonneg hl hp))

theorem student_loss_monotone_lam {g m l1 l2 p : Int} (hl : l1 <= l2) (hp : 0 <= p) :
    studentLoss g m l1 p <= studentLoss g m l2 p := by
  unfold studentLoss
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl hp) (g + m)

theorem film_affine_shift (s gain bias : Int) :
    (s * gain + bias) - bias = s * gain := Int.add_sub_cancel (s * gain) bias

theorem film_gain_pos {t : Int} (h : -1 < t) : 0 < 1 + t := by
  have ha := Int.add_lt_add_left h 1
  rw [Int.add_right_neg] at ha
  exact ha

theorem norm_factor_pos {n : Int} (h : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem hinge_triangle_upper {x y : Int} (hx : 0 <= posHinge x) (hy : 0 <= posHinge y) :
    0 <= posHinge x + posHinge y := Int.add_nonneg hx hy

theorem distillation_gap_chain {l1 l2 cap : Int} (h1 : l1 <= l2) (h2 : l2 <= cap) :
    l1 <= cap := Int.le_trans h1 h2

end AsymmetricTemporalHinge
