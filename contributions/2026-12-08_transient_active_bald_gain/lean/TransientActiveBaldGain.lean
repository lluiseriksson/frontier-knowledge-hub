/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11320
  Kourtesis et al. — Transient Active Learning BALD Disagreement & Fisher Trace
  (20 theorems, Init-only).
-/

namespace TransientActiveBaldGain

def fisherDen (fl fs : Int) : Int := 1 + fl + fs

def baldGap2 (p1 p2 : Int) : Int := (p1 - p2) * (p1 - p2)

def traceNum2 (f1 d2 f2 d1 : Int) : Int := f1 * d2 + f2 * d1

theorem tab_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem fisherDen_pos {fl fs : Int} (hl : 0 <= fl) (hs : 0 <= fs) : 0 < fisherDen fl fs :=
  Int.add_pos_of_pos_of_nonneg (Int.add_pos_of_pos_of_nonneg (by decide : (0 : Int) < 1) hl) hs

theorem fisherDen_ge_one {fl fs : Int} (hl : 0 <= fl) (hs : 0 <= fs) : 1 <= fisherDen fl fs := by
  unfold fisherDen
  have h := Int.add_le_add_left (Int.add_nonneg hl hs) 1
  rw [Int.add_zero] at h
  rw [<- Int.add_assoc 1 fl fs] at h
  exact h

theorem fisherDen_mono_fl {l1 l2 fs : Int} (hl : l1 <= l2) :
    fisherDen l1 fs <= fisherDen l2 fs :=
  Int.add_le_add_right (Int.add_le_add_left hl 1) fs

theorem fisherDen_mono_fs {fl s1 s2 : Int} (hs : s1 <= s2) :
    fisherDen fl s1 <= fisherDen fl s2 :=
  Int.add_le_add_left hs (1 + fl)

theorem baldGap2_nonneg (p1 p2 : Int) : 0 <= baldGap2 p1 p2 := tab_sq_nonneg (p1 - p2)

theorem baldGap2_consensus (p : Int) : baldGap2 p p = 0 := by
  unfold baldGap2
  rw [Int.sub_self, Int.mul_zero]

theorem baldGap2_symm (p1 p2 : Int) : baldGap2 p1 p2 = baldGap2 p2 p1 := by
  unfold baldGap2
  rw [<- Int.neg_sub p2 p1, Int.neg_mul_neg]

theorem baldGap2_shift (p1 p2 c : Int) : baldGap2 (p1 + c) (p2 + c) = baldGap2 p1 p2 := by
  unfold baldGap2
  rw [Int.add_sub_add_right]

theorem baldGap2_eq_jensen (p1 p2 : Int) :
    baldGap2 p1 p2 = 2 * (p1 * p1 + p2 * p2) - (p1 + p2) * (p1 + p2) := by
  unfold baldGap2
  have hp : (p1 + p2) * (p1 + p2) = (p1 * p1 + p2 * p2) + 2 * (p1 * p2) := by
    rw [Int.add_mul p1 p2 (p1 + p2), Int.mul_add p1 p1 p2, Int.mul_add p2 p1 p2, Int.mul_comm p2 p1]
    rw [Int.add_assoc (p1 * p1) (p1 * p2) (p1 * p2 + p2 * p2), <- Int.add_assoc (p1 * p2) (p1 * p2) (p2 * p2), <- Int.two_mul (p1 * p2)]
    rw [<- Int.add_assoc (p1 * p1) (2 * (p1 * p2)) (p2 * p2), Int.add_assoc (p1 * p1) (2 * (p1 * p2)) (p2 * p2)]
    rw [Int.add_comm (2 * (p1 * p2)) (p2 * p2), <- Int.add_assoc (p1 * p1) (p2 * p2) (2 * (p1 * p2))]
  have hm : (p1 - p2) * (p1 - p2) = (p1 * p1 + p2 * p2) + -(2 * (p1 * p2)) := by
    rw [Int.sub_mul p1 p2 (p1 - p2), Int.mul_sub p1 p1 p2, Int.mul_sub p2 p1 p2, Int.mul_comm p2 p1]
    rw [@Int.sub_eq_add_neg (p1 * p1 - p1 * p2) (p1 * p2 - p2 * p2), @Int.neg_sub (p1 * p2) (p2 * p2)]
    rw [@Int.sub_eq_add_neg (p1 * p1) (p1 * p2), @Int.sub_eq_add_neg (p2 * p2) (p1 * p2)]
    rw [Int.add_assoc (p1 * p1) (-(p1 * p2)) (p2 * p2 + -(p1 * p2))]
    rw [Int.add_comm (-(p1 * p2)) (p2 * p2 + -(p1 * p2)), Int.add_assoc (p2 * p2) (-(p1 * p2)) (-(p1 * p2))]
    rw [<- Int.add_assoc (p1 * p1) (p2 * p2) (-(p1 * p2) + -(p1 * p2))]
    rw [<- @Int.neg_add (p1 * p2) (p1 * p2), <- Int.two_mul (p1 * p2)]
  have hdiff : 2 * (p1 * p1 + p2 * p2) - (p1 + p2) * (p1 + p2) = (p1 - p2) * (p1 - p2) := by
    rw [hp, hm, Int.two_mul (p1 * p1 + p2 * p2)]
    rw [@Int.sub_eq_add_neg ((p1 * p1 + p2 * p2) + (p1 * p1 + p2 * p2)) ((p1 * p1 + p2 * p2) + 2 * (p1 * p2))]
    rw [@Int.neg_add (p1 * p1 + p2 * p2) (2 * (p1 * p2))]
    rw [Int.add_assoc (p1 * p1 + p2 * p2) (p1 * p1 + p2 * p2) (-(p1 * p1 + p2 * p2) + -(2 * (p1 * p2)))]
    rw [<- Int.add_assoc (p1 * p1 + p2 * p2) (-(p1 * p1 + p2 * p2)) (-(2 * (p1 * p2)))]
    rw [Int.add_right_neg, Int.zero_add]
  exact hdiff.symm

theorem traceNum2_nonneg {f1 d2 f2 d1 : Int}
    (hf1 : 0 <= f1) (hd2 : 0 <= d2) (hf2 : 0 <= f2) (hd1 : 0 <= d1) :
    0 <= traceNum2 f1 d2 f2 d1 :=
  Int.add_nonneg (Int.mul_nonneg hf1 hd2) (Int.mul_nonneg hf2 hd1)

theorem traceNum2_comm (f1 d2 f2 d1 : Int) : traceNum2 f1 d2 f2 d1 = traceNum2 f2 d1 f1 d2 :=
  Int.add_comm _ _

theorem traceNum2_zero_fu (d2 d1 : Int) : traceNum2 0 d2 0 d1 = 0 := by
  unfold traceNum2
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem traceNum2_mono_f1 {a1 a2 d2 f2 d1 : Int} (ha : a1 <= a2) (hd : 0 <= d2) :
    traceNum2 a1 d2 f2 d1 <= traceNum2 a2 d2 f2 d1 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right ha hd) (f2 * d1)

theorem baldGap2_even (p1 p2 : Int) : baldGap2 (-p1) (-p2) = baldGap2 p1 p2 := by
  unfold baldGap2
  have h : -p1 - -p2 = -(p1 - p2) := by
    rw [@Int.sub_eq_add_neg (-p1) (-p2), Int.neg_neg, @Int.neg_sub p1 p2]
    rw [@Int.sub_eq_add_neg p2 p1, Int.add_comm p2 (-p1)]
  rw [h, Int.neg_mul_neg]

theorem baldGap2_zero_right (p1 : Int) : baldGap2 p1 0 = p1 * p1 := by
  unfold baldGap2
  rw [Int.sub_zero]

theorem fisherDen_sample : fisherDen 2 3 = 6 := rfl

theorem baldGap2_sample : baldGap2 3 7 = 16 := rfl

theorem traceNum2_sample : traceNum2 2 5 3 4 = 22 := rfl

theorem baldGap2_zero_sample : baldGap2 5 5 = 0 := rfl

end TransientActiveBaldGain
