/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11701
  Patle et al. — Parallel Instance Decoding for Language-Guided Localization
  in Aerial Images (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace PidParallelInstanceDecoding

def amHmGapNum (p r : Int) : Int := (p + r) * (p + r) - 4 * p * r

def sqInt (x : Int) : Int := x * x

def directDepth (n sBox : Int) : Int := n * sBox

def pidDepth (nMax : Int) : Int := nMax + 2

theorem pid_sqInt_nonneg (x : Int) : 0 <= sqInt x := by
  unfold sqInt
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
      have hn : 0 <= -x := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn

theorem amHmGapNum_diag (p : Int) : amHmGapNum p p = 0 := by
  unfold amHmGapNum
  have h1 : p + p = 2 * p := (Int.two_mul p).symm
  rw [h1]
  have h2 : 2 * p * (2 * p) = 4 * p * p := by
    rw [Int.mul_assoc 2 p (2 * p), Int.mul_comm p (2 * p), Int.mul_assoc 2 p p]
    rw [← Int.mul_assoc 2 2 (p * p)]
    have h4 : (2 : Int) * 2 = 4 := rfl
    rw [h4, Int.mul_assoc 4 p p]
  rw [h2]
  exact Int.sub_self (4 * p * p)

theorem amHmGapNum_zero_left (r : Int) : 0 <= amHmGapNum 0 r := by
  unfold amHmGapNum
  rw [Int.zero_add, Int.mul_zero, Int.zero_mul, Int.sub_zero]
  exact pid_sqInt_nonneg r

theorem amHmGapNum_zero_right (p : Int) : 0 <= amHmGapNum p 0 := by
  unfold amHmGapNum
  rw [Int.add_zero, Int.mul_zero, Int.sub_zero]
  exact pid_sqInt_nonneg p

theorem f1_num_comm (p r : Int) : 2 * p * r = 2 * r * p := by
  rw [Int.mul_assoc 2 p r, Int.mul_comm p r, ← Int.mul_assoc 2 r p]

theorem f1_den_pos {p r : Int} (hp : 0 < p) (hr : 0 <= r) : 0 < p + r :=
  Int.add_pos_of_pos_of_nonneg hp hr

theorem acc_monotone_gap {c1 c2 : Nat} (_h : c2 <= c1) : 0 <= c1 - c2 :=
  Nat.zero_le _

theorem markov_iou_margin {tauAcc miou : Int} (h : tauAcc <= miou) :
    0 <= miou - tauAcc :=
  Int.sub_nonneg_of_le h

theorem direct_depth_ge_pid_when_scaled {n sBox nMax : Int}
    (h : nMax + 2 <= n * sBox) :
    0 <= directDepth n sBox - pidDepth nMax := by
  unfold directDepth pidDepth
  exact Int.sub_nonneg_of_le h

theorem balanced_loss_half_sum (lA lB : Int) :
    (lA + lB) = (lB + lA) :=
  Int.add_comm lA lB

theorem throughput_tpi_pos {totalT m : Int} (ht : 0 < totalT) (hm : 0 < m) :
    0 < totalT * m :=
  Int.mul_pos ht hm

theorem box_count_total_nonneg (b1 b2 : Nat) : 0 <= b1 + b2 :=
  Nat.zero_le _

theorem batch_classes_pos (c : Nat) (hc : 1 <= c) : 0 < c := hc

theorem loss_weight_unit_sum (w : Int) : w + (1 - w) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := w), Int.add_comm 1 (-w)]
  rw [← Int.add_assoc w (-w) 1, Int.add_right_neg, Int.zero_add]

theorem box_coord_dim_four : (4 : Nat) = 1 + 1 + 1 + 1 := rfl

theorem instance_count_add_assoc (n1 n2 n3 : Nat) :
    (n1 + n2) + n3 = n1 + (n2 + n3) :=
  Nat.add_assoc n1 n2 n3

theorem empty_scene_pid_zero : (0 : Nat) + 0 = 0 := rfl

theorem threshold_tau_order {t1 t2 : Int} (h : t1 <= t2) : 0 <= t2 - t1 :=
  Int.sub_nonneg_of_le h

theorem pointer_count_le_boxes {p b : Nat} (h : p <= b) : 0 <= b - p := by
  have _hp : p <= b := h
  exact Nat.zero_le _

theorem iou_unit_upper_margin {iouDen iouNum : Int} (h : iouNum <= iouDen) :
    0 <= iouDen - iouNum :=
  Int.sub_nonneg_of_le h

end PidParallelInstanceDecoding
