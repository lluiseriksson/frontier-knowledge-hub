/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11029
  Kang et al. — DRAFT Distribution-Aware Score Adjustment & Sampled Fidelity Testing
  (20 theorems, Init-only).
-/

namespace DraftRademacherAdjust

def hingePos (x : Int) : Int := if _h : 0 <= x then x else 0

def adjScore (y lam pen : Int) : Int := y - lam * hingePos pen

def rankPass (vCat cnt tau sampL : Int) : Prop := vCat * cnt <= tau * sampL

theorem hingePos_nonneg (x : Int) : 0 <= hingePos x := by
  unfold hingePos
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h =>
    rw [dite_eq_left h]
    exact h
  | isFalse h =>
    rw [dite_eq_right h]
    exact Int.le_refl 0

theorem hingePos_eq_self {x : Int} (h : 0 <= x) : hingePos x = x := by
  unfold hingePos
  exact dite_eq_left h

theorem hingePos_eq_zero {x : Int} (h : x <= 0) : hingePos x = 0 := by
  unfold hingePos
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h0 =>
    have heq : x = 0 := Int.le_antisymm h h0
    rw [dite_eq_left h0, heq]
  | isFalse h0 => exact dite_eq_right h0

theorem hingePos_idem (x : Int) : hingePos (hingePos x) = hingePos x :=
  hingePos_eq_self (hingePos_nonneg x)

theorem hingePos_mono {x y : Int} (h : x <= y) : hingePos x <= hingePos y := by
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue hx =>
    have hy : 0 <= y := Int.le_trans hx h
    rw [hingePos_eq_self hx, hingePos_eq_self hy]
    exact h
  | isFalse hnx =>
    have hx0 : x <= 0 := Int.le_of_lt (Int.lt_of_not_ge hnx)
    rw [hingePos_eq_zero hx0]
    exact hingePos_nonneg y

theorem hingePos_sub_flip (a b : Int) : hingePos (a - b) - hingePos (b - a) = a - b := by
  match Int.le_total b a with
  | Or.inl hba =>
    have hab : 0 <= a - b := Int.sub_nonneg_of_le hba
    have hba0 : b - a <= 0 := Int.sub_nonpos_of_le hba
    rw [hingePos_eq_self hab, hingePos_eq_zero hba0, Int.sub_zero]
  | Or.inr hab =>
    have hab0 : a - b <= 0 := Int.sub_nonpos_of_le hab
    have hba0 : 0 <= b - a := Int.sub_nonneg_of_le hab
    rw [hingePos_eq_zero hab0, hingePos_eq_self hba0, Int.zero_sub]
    rw [@Int.sub_eq_add_neg b a, @Int.neg_add b (-a), Int.neg_neg, Int.add_comm (-b) a]
    rw [<- @Int.sub_eq_add_neg a b]

theorem adjScore_le_orig {y lam pen : Int} (hl : 0 <= lam) : adjScore y lam pen <= y := by
  unfold adjScore
  exact Int.sub_le_self y (Int.mul_nonneg hl (hingePos_nonneg pen))

theorem adjScore_no_penalty {y lam pen : Int} (hp : pen <= 0) : adjScore y lam pen = y := by
  unfold adjScore
  rw [hingePos_eq_zero hp, Int.mul_zero, Int.sub_zero]

theorem adjScore_overgen {y lam pen : Int} (hp : 0 <= pen) :
    adjScore y lam pen = y - lam * pen := by
  unfold adjScore
  rw [hingePos_eq_self hp]

theorem adjScore_strict_drop {y lam pen : Int} (hl : 0 < lam) (hp : 0 < pen) :
    adjScore y lam pen < y := by
  rw [adjScore_overgen (Int.le_of_lt hp)]
  exact Int.sub_lt_self y (Int.mul_pos hl hp)

theorem adjScore_zero_lam (y pen : Int) : adjScore y 0 pen = y := by
  unfold adjScore
  rw [Int.zero_mul, Int.sub_zero]

theorem adjScore_anti_pen {y lam p1 p2 : Int} (hl : 0 <= lam) (hp : p1 <= p2) :
    adjScore y lam p2 <= adjScore y lam p1 := by
  unfold adjScore
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left (hingePos_mono hp) hl) y

theorem adjScore_anti_lam {y l1 l2 pen : Int} (hl : l1 <= l2) :
    adjScore y l2 pen <= adjScore y l1 pen := by
  unfold adjScore
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hl (hingePos_nonneg pen)) y

theorem adjScore_shift_y (y d lam pen : Int) :
    adjScore (y + d) lam pen = adjScore y lam pen + d := by
  unfold adjScore
  rw [@Int.sub_eq_add_neg (y + d) (lam * hingePos pen), Int.add_assoc y d (-(lam * hingePos pen))]
  rw [Int.add_comm d (-(lam * hingePos pen)), <- Int.add_assoc y (-(lam * hingePos pen)) d]
  rw [<- @Int.sub_eq_add_neg y (lam * hingePos pen)]

theorem rankPass_zero (vCat tau sampL : Int) (ht : 0 <= tau) (hl : 0 <= sampL) :
    rankPass vCat 0 tau sampL := by
  unfold rankPass
  rw [Int.mul_zero]
  exact Int.mul_nonneg ht hl

theorem rankPass_mono_tau {vCat cnt t1 t2 sampL : Int} (hl : 0 <= sampL) (ht : t1 <= t2)
    (hp : rankPass vCat cnt t1 sampL) : rankPass vCat cnt t2 sampL :=
  Int.le_trans hp (Int.mul_le_mul_of_nonneg_right ht hl)

theorem rankPass_mono_cnt {vCat c1 c2 tau sampL : Int} (hv : 0 <= vCat) (hc : c1 <= c2)
    (hp : rankPass vCat c2 tau sampL) : rankPass vCat c1 tau sampL :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_left hc hv) hp

theorem rankPass_scale_sample {vCat cnt tau sampL k : Int} (hk : 0 <= k)
    (hp : rankPass vCat cnt tau sampL) : rankPass vCat (k * cnt) tau (k * sampL) := by
  unfold rankPass at *
  rw [<- Int.mul_assoc vCat k cnt, Int.mul_comm vCat k, Int.mul_assoc k vCat cnt]
  rw [<- Int.mul_assoc tau k sampL, Int.mul_comm tau k, Int.mul_assoc k tau sampL]
  exact Int.mul_le_mul_of_nonneg_left hp hk

theorem rankPass_full_catalog {vCat cnt tau : Int} (hv : 0 < vCat)
    (hp : rankPass vCat cnt tau vCat) : cnt <= tau := by
  unfold rankPass at hp
  rw [Int.mul_comm vCat cnt] at hp
  exact Int.le_of_mul_le_mul_right hp hv

theorem rademacher_ab_sq (a b : Int) : (a + b) * (a + b) <= 2 * (a * a + b * b) := by
  apply Int.le_of_sub_nonneg
  have hsq : 0 <= (a - b) * (a - b) := by
    match Int.le_total 0 (a - b) with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      rw [<- Int.neg_mul_neg (a - b) (a - b)]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)
  have hex : 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    rw [Int.mul_add 2 (a * a) (b * b), Int.two_mul (a * a), Int.two_mul (b * b)]
    rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
    rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
    rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
    rw [<- Int.two_mul (a * b)]
    rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
    rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
    rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
    rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
    rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
    rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b)]
    rw [@Int.sub_eq_add_neg ((a * a + a * a) + (b * b + b * b)) ((a * a + b * b) + 2 * (a * b))]
    rw [@Int.neg_add (a * a + b * b) (2 * (a * b)), @Int.neg_add (a * a) (b * b)]
    have hsplit : ((a * a + a * a) + (b * b + b * b)) + ((-(a * a) + -(b * b)) + -(2 * (a * b))) =
        (a * a + b * b) + -(2 * (a * b)) := by
      rw [<- Int.add_assoc ((a * a + a * a) + (b * b + b * b)) (-(a * a) + -(b * b)) (-(2 * (a * b)))]
      have hcore : ((a * a + a * a) + (b * b + b * b)) + (-(a * a) + -(b * b)) = a * a + b * b := by
        rw [Int.add_assoc (a * a + a * a) (b * b + b * b) (-(a * a) + -(b * b))]
        rw [Int.add_comm (b * b + b * b) (-(a * a) + -(b * b)), Int.add_assoc (-(a * a)) (-(b * b)) (b * b + b * b)]
        rw [Int.add_comm (-(b * b)) (b * b + b * b), Int.add_assoc (b * b) (b * b) (-(b * b)), Int.add_right_neg, Int.add_zero]
        rw [Int.add_assoc (a * a) (a * a) (-(a * a) + b * b), <- Int.add_assoc (a * a) (-(a * a)) (b * b), Int.add_right_neg, Int.zero_add]
      rw [hcore]
    rw [hsplit]
  rw [hex]
  exact hsq

end DraftRademacherAdjust
