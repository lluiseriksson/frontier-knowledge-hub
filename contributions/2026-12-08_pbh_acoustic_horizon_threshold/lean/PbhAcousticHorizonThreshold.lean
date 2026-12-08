/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11403
  Musco & Riotto — PBH Acoustic Horizon & Longitudinal Metric
  (20 theorems, Init-only).
-/

namespace PbhAcousticHorizonThreshold

def g00Pert (psi : Int) : Int := -(1 + 2 * psi)

def giiPert (psi : Int) : Int := 1 - 2 * psi

def soundHor3Sq (tau : Int) : Int := tau * tau

theorem g00Pert_zero : g00Pert 0 = -1 := rfl

theorem giiPert_zero : giiPert 0 = 1 := rfl

theorem metric_trace_sum (psi : Int) : g00Pert psi + giiPert psi = -(4 * psi) := by
  unfold g00Pert giiPert
  rw [@Int.neg_add 1 (2 * psi), @Int.sub_eq_add_neg 1 (2 * psi)]
  rw [Int.add_assoc (-1) (-(2 * psi)) (1 + -(2 * psi))]
  rw [Int.add_comm (-(2 * psi)) (1 + -(2 * psi)), <- Int.add_assoc (-1) (1 + -(2 * psi)) (-(2 * psi))]
  have h1 : (-1 : Int) + (1 + -(2 * psi)) = -(2 * psi) := by
    rw [<- Int.add_assoc (-1) 1 (-(2 * psi)), Int.add_left_neg, Int.zero_add]
  have h22 : (2 : Int) + 2 = 4 := rfl
  have h4 : 2 * psi + 2 * psi = 4 * psi := by
    rw [<- Int.add_mul 2 2 psi, h22]
  rw [h1, <- @Int.neg_add (2 * psi) (2 * psi), h4]

theorem metric_gap_invariant (psi : Int) : giiPert psi - g00Pert psi = 2 := by
  unfold g00Pert giiPert
  rw [@Int.sub_eq_add_neg (1 - 2 * psi) (-(1 + 2 * psi)), Int.neg_neg]
  rw [@Int.sub_eq_add_neg 1 (2 * psi), Int.add_assoc 1 (-(2 * psi)) (1 + 2 * psi)]
  rw [Int.add_comm 1 (2 * psi), <- Int.add_assoc (-(2 * psi)) (2 * psi) 1, Int.add_left_neg, Int.zero_add]
  decide

theorem g00Pert_anti_psi {p1 p2 : Int} (h : p1 <= p2) : g00Pert p2 <= g00Pert p1 := by
  unfold g00Pert
  exact Int.neg_le_neg (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 2))) 1)

theorem giiPert_anti_psi {p1 p2 : Int} (h : p1 <= p2) : giiPert p2 <= giiPert p1 := by
  unfold giiPert
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 2))) 1

theorem giiPert_nonneg_bound {psi : Int} (h : 2 * psi <= 1) : 0 <= giiPert psi :=
  Int.sub_nonneg_of_le h

theorem g00Pert_nonpos_bound {psi : Int} (h : 0 <= psi) : g00Pert psi <= 0 := by
  unfold g00Pert
  have h1 : 0 <= 1 + 2 * psi :=
    Int.add_nonneg (Int.le_of_lt (by decide : (0 : Int) < 1)) (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) h)
  exact Int.neg_nonpos_of_nonneg h1

theorem giiPert_lt_one {psi : Int} (h : 0 < psi) : giiPert psi < 1 := by
  unfold giiPert
  have hp : 0 < 2 * psi := Int.mul_pos (by decide : (0 : Int) < 2) h
  have hneg : -(2 * psi) < 0 := by
    have h0 := Int.neg_lt_neg hp
    rw [Int.neg_zero] at h0
    exact h0
  rw [@Int.sub_eq_add_neg 1 (2 * psi)]
  have hlt : 1 + -(2 * psi) < 1 + 0 := Int.add_lt_add_left hneg 1
  rw [Int.add_zero] at hlt
  exact hlt

theorem soundHor3Sq_nonneg (tau : Int) : 0 <= soundHor3Sq tau := by
  unfold soundHor3Sq
  cases (inferInstance : Decidable (0 <= tau)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem soundHor3Sq_zero : soundHor3Sq 0 = 0 := rfl

theorem soundHor3Sq_even (tau : Int) : soundHor3Sq (-tau) = soundHor3Sq tau := by
  unfold soundHor3Sq
  exact Int.neg_mul_neg tau tau

theorem soundHor3Sq_mono_nonneg {t1 t2 : Int} (h0 : 0 <= t1) (h : t1 <= t2) :
    soundHor3Sq t1 <= soundHor3Sq t2 :=
  Int.mul_le_mul h h h0 (Int.le_trans h0 h)

theorem soundHor3Sq_add_two (a b : Int) :
    soundHor3Sq (a + b) = soundHor3Sq a + 2 * (a * b) + soundHor3Sq b := by
  unfold soundHor3Sq
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b]
  rw [Int.mul_comm b a, Int.add_assoc (a * a) (a * b) (a * b + b * b)]
  rw [<- Int.add_assoc (a * b) (a * b) (b * b), <- Int.two_mul (a * b)]
  rw [<- Int.add_assoc (a * a) (2 * (a * b)) (b * b)]

theorem metric_gauge_symm (psi : Int) : giiPert psi - (-g00Pert psi) = -(4 * psi) := by
  unfold g00Pert giiPert
  rw [Int.neg_neg, @Int.sub_eq_add_neg (1 - 2 * psi) (1 + 2 * psi), @Int.neg_add 1 (2 * psi)]
  rw [@Int.sub_eq_add_neg 1 (2 * psi), Int.add_assoc 1 (-(2 * psi)) (-1 + -(2 * psi))]
  rw [Int.add_comm (-1) (-(2 * psi)), <- Int.add_assoc (-(2 * psi)) (-(2 * psi)) (-1)]
  rw [Int.add_comm (-(2 * psi) + -(2 * psi)) (-1), <- Int.add_assoc 1 (-1) (-(2 * psi) + -(2 * psi))]
  rw [Int.add_right_neg, Int.zero_add]
  have h22 : (2 : Int) + 2 = 4 := rfl
  have h4 : 2 * psi + 2 * psi = 4 * psi := by
    rw [<- Int.add_mul 2 2 psi, h22]
  rw [<- @Int.neg_add (2 * psi) (2 * psi), h4]

theorem soundHor3Sq_unit : soundHor3Sq 1 = 1 := rfl

theorem soundHor3Sq_sample3 : soundHor3Sq 3 = 9 := rfl

theorem g00Pert_sample : g00Pert 2 = -5 := rfl

theorem giiPert_sample : giiPert 2 = -3 := rfl

theorem metric_gap_sample : giiPert 5 - g00Pert 5 = 2 := rfl

end PbhAcousticHorizonThreshold
