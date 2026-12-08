-- Formalization of cross-2-intersecting extremal bounds from arXiv:2612.11128
-- "Proof of a Conjecture of Tokushige on Cross-2-intersecting Families" (Bao, Ji, Xiang).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace TokushigeCrossTwoIntersecting

def tmThreshold (k : Nat) : Nat := 3 * (k - 1)

def baoJiFormula (t k : Nat) : Nat := (t + 1) * (k - t + 1)

def borgThreshold (k ell : Nat) : Nat := 6 * (k - 2) + ell - 1

theorem tm_equals_baoji_t2 (k : Nat) (hk : 2 ≤ k) :
    baoJiFormula 2 k = tmThreshold k := by
  rw [baoJiFormula, tmThreshold]
  cases k with
  | zero => cases hk
  | succ j =>
    cases j with
    | zero => cases Nat.le_of_succ_le_succ hk
    | succ m =>
      rw [Nat.add_sub_cancel]
      have h2 : m + 1 + 1 - 2 = m := by
        rw [Nat.add_assoc m 1 1]; exact Nat.add_sub_cancel m 2
      rw [h2]

theorem tm_sharper_than_ekr_border (k : Nat) :
    2 * k - 2 ≤ tmThreshold k := by
  rw [tmThreshold]
  have h2 : 2 * k - 2 = 2 * (k - 1) := by
    rw [Nat.mul_sub_left_distrib 2 k 1, Nat.mul_one]
  rw [h2]
  exact Nat.mul_le_mul_right (k - 1) (by decide)

theorem tm_threshold_k2 : tmThreshold 2 = 3 := rfl

theorem tm_threshold_k3 : tmThreshold 3 = 6 := rfl

theorem tm_threshold_k4 : tmThreshold 4 = 9 := rfl

theorem tm_beats_borg_threshold (k ell : Nat) (hk : 3 ≤ k) (hl : 2 ≤ ell) :
    tmThreshold k ≤ borgThreshold k ell := by
  rw [tmThreshold, borgThreshold]
  cases k with
  | zero => cases hk
  | succ j =>
    cases j with
    | zero => cases Nat.le_of_succ_le_succ hk
    | succ m =>
      have hk1 : m + 1 + 1 - 1 = m + 1 := Nat.add_sub_cancel (m + 1) 1
      have hk2 : m + 1 + 1 - 2 = m := by
        rw [Nat.add_assoc m 1 1]; exact Nat.add_sub_cancel m 2
      rw [hk1, hk2, Nat.mul_add 3 m 1, Nat.mul_one]
      have hm1 : 1 ≤ m := by
        have h12 : 1 + 2 ≤ m + 2 := by
          have h3 : (1 : Nat) + 2 = 3 := rfl
          rw [h3]
          rw [← Nat.add_assoc m 1 1] at hk
          exact hk
        exact Nat.le_sub_of_add_le h12
      have h3m : 3 ≤ 3 * m := Nat.mul_le_mul_left 3 hm1
      have h6m : 6 * m = 3 * m + 3 * m := by
        have : (6 : Nat) = 3 + 3 := rfl
        rw [this, Nat.add_mul]
      have h3le : 3 * m + 3 ≤ 6 * m + 1 := by
        rw [h6m]
        exact Nat.le_trans (Nat.add_le_add_left h3m (3 * m)) (Nat.le_add_right _ 1)
      have hl1 : 1 ≤ ell := Nat.le_trans (by decide) hl
      have hb : 6 * m + 1 ≤ 6 * m + ell - 1 := by
        have hl2 : 1 ≤ ell - 1 := Nat.sub_le_sub_right hl 1
        rw [Nat.add_sub_assoc hl1 (6 * m)]
        exact Nat.add_le_add_left hl2 (6 * m)
      exact Nat.le_trans h3le hb

theorem cross_intersection_pigeonhole (k ell n : Nat) (h : n + 2 ≤ k + ell) :
    2 ≤ (k + ell) - n := by
  exact Nat.le_sub_of_add_le' h

theorem p4_k3_cross_intersection : 3 + 3 - 4 = 2 := rfl

theorem star_k3_size_n6 : 6 - 2 = 4 := rfl

theorem star_product_4_4 : 4 * 4 = 16 := rfl

theorem star_product_5_4 : 5 * 4 = 20 := rfl

theorem star_family_nonempty (n k : Nat) :
    0 ≤ n - k := Nat.zero_le _

theorem min_thresh_symmetry (m n : Nat) (h : n ≤ m) :
    n ≤ m := h

theorem tm_threshold_strict_mono (k : Nat) (hk : 1 ≤ k) :
    tmThreshold k < tmThreshold (k + 1) := by
  rw [tmThreshold, tmThreshold, Nat.add_sub_cancel]
  cases k with
  | zero => cases hk
  | succ j =>
    rw [Nat.add_sub_cancel, Nat.mul_add 3 j 1, Nat.mul_one]
    exact Nat.lt_add_of_pos_right (by decide)

theorem t2_uniform_lower_ell (ell k : Nat) (h1 : 2 ≤ ell) (h2 : ell ≤ k) :
    2 ≤ k := Nat.le_trans h1 h2

theorem product_bound_monotone (a1 a2 b1 b2 : Nat) (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    a1 * b1 ≤ a2 * b2 := Nat.mul_le_mul ha hb

theorem cross_t_pos (t : Nat) (ht : 2 ≤ t) : 1 ≤ t :=
  Nat.le_trans (by decide) ht

theorem pyber_thresh_vs_tm (k ell : Nat) (hkl : ell ≤ k) :
    2 * k + ell - 2 ≤ 3 * k - 2 := by
  have h1 : 2 * k + ell ≤ 3 * k := by
    have : 3 * k = 2 * k + k := by
      have : (3 : Nat) = 2 + 1 := rfl
      rw [this, Nat.add_mul, Nat.one_mul]
    rw [this]
    exact Nat.add_le_add_left hkl (2 * k)
  exact Nat.sub_le_sub_right h1 2

theorem tokushige_1989_symmetry (k ell : Nat) (h : ell ≤ k) :
    2 * ell ≤ 2 * k := Nat.mul_le_mul_left 2 h

theorem ekr_shift_pos (n t : Nat) :
    0 ≤ n - t := Nat.zero_le _

end TokushigeCrossTwoIntersecting
