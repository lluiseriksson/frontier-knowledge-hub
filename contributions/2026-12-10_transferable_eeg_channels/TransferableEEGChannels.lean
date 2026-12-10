/-
TransferableEEGChannels — Formal verification of Frank-Wolfe simplex updates:
direction sum d_i = 0, convex step preservation in simplex sum(alpha') = S,
duality gap nonnegativity alpha^T u - u_q >= 0, Straight-Through Estimator
identity s + (h - s) = h, and Jaccard union-intersection cardinality
(arXiv:2612.09349).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace TransferableEEGChannels

theorem fw_dir_sum_zero (S a1 a2 a3 : Int) (hsum : a1 + a2 + a3 = S) :
    (S - a1) + (0 - a2) + (0 - a3) = 0 := by
  simp only [Int.sub_eq_add_neg, Int.zero_add]
  have hre : S + -a1 + -a2 + -a3 = S + -(a1 + a2 + a3) := by
    simp only [Int.neg_add]
    ac_rfl
  rw [hre, hsum, Int.add_right_neg]

theorem fw_simplex_sum_preserved (S a1 a2 a3 d1 d2 d3 eta : Int)
    (ha : a1 + a2 + a3 = S) (hd : d1 + d2 + d3 = 0) :
    (a1 * S + eta * d1) + (a2 * S + eta * d2) + (a3 * S + eta * d3) = S * S := by
  have hre : (a1 * S + eta * d1) + (a2 * S + eta * d2) + (a3 * S + eta * d3) =
      (a1 + a2 + a3) * S + eta * (d1 + d2 + d3) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add]
    ac_rfl
  rw [hre, ha, hd, Int.mul_zero, Int.add_zero]

theorem fw_simplex_coord_nonneg (S a d eta : Int)
    (ha : 0 ≤ a) (heta0 : 0 ≤ eta) (heta1 : eta ≤ S) (hstep : a + d = S ∨ d = -a) :
    0 ≤ a * S + eta * d := by
  rcases hstep with heq | hzero
  · have hd : d = S - a := by
      rw [← heq]
      simp only [Int.sub_eq_add_neg]
      have : a + d + -a = d + (a + -a) := by ac_rfl
      rw [this, Int.add_right_neg, Int.add_zero]
    rw [hd, Int.mul_sub]
    have hre : a * S + (eta * S - eta * a) = (S - eta) * a + eta * S := by
      rw [Int.sub_mul]
      simp only [Int.sub_eq_add_neg]
      ac_rfl
    rw [hre]
    have hS_eta : 0 ≤ S - eta := Int.sub_nonneg_of_le heta1
    have hS_pos : 0 ≤ S := Int.le_trans heta0 heta1
    exact Int.add_nonneg (Int.mul_nonneg hS_eta ha) (Int.mul_nonneg heta0 hS_pos)
  · rw [hzero, Int.mul_neg]
    have hre : a * S + -(eta * a) = a * (S - eta) := by
      rw [Int.mul_sub, Int.sub_eq_add_neg]
      have hm : a * eta = eta * a := Int.mul_comm a eta
      rw [hm]
    rw [hre]
    exact Int.mul_nonneg ha (Int.sub_nonneg_of_le heta1)

theorem fw_gap_dual_form (S a1 a2 a3 u1 u2 u3 uq : Int) (ha : a1 + a2 + a3 = S) :
    (a1 * u1 + a2 * u2 + a3 * u3) - S * uq =
      a1 * (u1 - uq) + a2 * (u2 - uq) + a3 * (u3 - uq) := by
  rw [Int.mul_sub, Int.mul_sub, Int.mul_sub]
  have hre : (a1 * u1 - a1 * uq) + (a2 * u2 - a2 * uq) + (a3 * u3 - a3 * uq) =
      (a1 * u1 + a2 * u2 + a3 * u3) - (a1 + a2 + a3) * uq := by
    rw [Int.add_mul, Int.add_mul]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [hre, ha]

theorem fw_gap_nonneg (S a1 a2 a3 u1 u2 u3 uq : Int)
    (ha : a1 + a2 + a3 = S) (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (ha3 : 0 ≤ a3)
    (hu1 : uq ≤ u1) (hu2 : uq ≤ u2) (hu3 : uq ≤ u3) :
    0 ≤ (a1 * u1 + a2 * u2 + a3 * u3) - S * uq := by
  rw [fw_gap_dual_form S a1 a2 a3 u1 u2 u3 uq ha]
  exact Int.add_nonneg
    (Int.add_nonneg (Int.mul_nonneg ha1 (Int.sub_nonneg_of_le hu1))
      (Int.mul_nonneg ha2 (Int.sub_nonneg_of_le hu2)))
    (Int.mul_nonneg ha3 (Int.sub_nonneg_of_le hu3))

theorem fw_neg_dir_dot (a1 a2 u1 u2 : Int) :
    -((1 - a1) * u1 + (0 - a2) * u2) = a1 * u1 + a2 * u2 - u1 := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.one_mul, Int.zero_add, Int.neg_mul, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem ste_forward_identity (s h : Int) : s + (h - s) = h := by
  rw [Int.add_comm s (h - s), Int.sub_add_cancel]

theorem ste_difference_cancel (s h : Int) : (s + (h - s)) - h = 0 := by
  rw [ste_forward_identity, Int.sub_self]

theorem topk_mask_binary_sq (b : Bool) :
    (if b then (1 : Nat) else 0) * (if b then 1 else 0) = (if b then 1 else 0) := by
  cases b <;> rfl

theorem topk_budget_le_total (k total : Nat) (h : k ≤ total) : k - total = 0 :=
  Nat.sub_eq_zero_of_le h

theorem jaccard_inclusion_exclusion (a b inter union : Nat)
    (h : union + inter = a + b) :
    a + b - inter = union := by
  rw [← h, Nat.add_sub_cancel]

theorem jaccard_num_le_denom (a b inter union : Nat)
    (ha : inter ≤ a) (hb : inter ≤ b) (h : union + inter = a + b) :
    inter ≤ union := by
  have hsum : inter + inter ≤ a + b := Nat.add_le_add ha hb
  rw [← h] at hsum
  exact Nat.le_of_add_le_add_right hsum

theorem jaccard_self_union (a : Nat) : a + a - a = a := Nat.add_sub_cancel a a

theorem gram_diag_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg hn hn

theorem budget_mask_sum_four (b1 b2 b3 b4 : Nat)
    (h1 : b1 ≤ 1) (h2 : b2 ≤ 1) (h3 : b3 ≤ 1) (h4 : b4 ≤ 1) :
    b1 + b2 + b3 + b4 ≤ 4 :=
  Nat.add_le_add (Nat.add_le_add (Nat.add_le_add h1 h2) h3) h4

theorem step_clip_lower (eta : Int) : 0 ≤ (if eta ≤ 0 then (0 : Int) else eta) := by
  split
  · exact Int.le_refl 0
  · rename_i hnot
    rcases Int.le_total eta 0 with h | h
    · exact absurd h hnot
    · exact h

theorem step_clip_upper (eta S : Int) (hS : 0 ≤ S) :
    (if S ≤ eta then S else if eta ≤ 0 then 0 else eta) ≤ S := by
  split
  · exact Int.le_refl S
  · rename_i hnot
    split
    · exact hS
    · rcases Int.le_total S eta with h | h
      · exact absurd h hnot
      · exact h

theorem eeg_channel_drop_nonneg (K C : Nat) (h : K ≤ C) : K + (C - K) = C :=
  Nat.add_sub_of_le h

theorem simplex_midpoint_witness :
    (4 : Int) * 3 + 4 * (-3) + (6 * 2 + 6 * (-2)) = 0 := by decide

theorem jaccard_witness_3_4 :
    (2 : Nat) ≤ 4 ∧ 4 + 2 = 3 + 3 := by decide

end TransferableEEGChannels
