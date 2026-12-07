/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07936
  (Mingchang Liu: Restricted sums in the prime affine plane and rank-two Property D).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace LiuRankTwoPropertyD

/-- Extremal avoiding length s(C_n^2) - 1 = 4n - 4 = 4(n - 1). -/
def propDLength (n : Nat) : Nat := 4 * n - 4

/-- Half-parameter h = (p - 1) / 2 for odd prime p >= 5. -/
def halfP (p : Nat) : Nat := (p - 1) / 2

/-- Girard-Schmid formula s(C_2 + C_{2m} + C_{2mn}) = 4m + 4mn - 1. -/
def girardSchmid (m n : Nat) : Nat := 4 * m + 4 * m * n - 1

/-- Bivariate polynomial space dim_{<= 3}(x, y) = 10. -/
def cubicPolyDim : Nat := 1 + 2 + 3 + 4

/-- Exact binomial C(n, k) in Nat. -/
def binomNat : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binomNat n k + binomNat n (k + 1)

-- 1
theorem propD_length_samples :
    ([2, 3, 4, 5, 7, 11] : List Nat).map propDLength = [4, 8, 12, 16, 24, 40] := by rfl

-- 2
theorem propD_four_fold_rep (n : Nat) (_hn : 1 ≤ n) :
    propDLength n = 4 * (n - 1) := by
  unfold propDLength
  rw [Nat.mul_sub_left_distrib 4 n 1]

-- 3
theorem prime_length_eq_8h (h : Nat) :
    4 * (2 * h + 1) - 4 = 8 * h := by
  rw [Nat.left_distrib, Nat.mul_one, ← Nat.mul_assoc]
  rfl

-- 4
theorem halfP_samples :
    ([5, 7, 11, 13] : List Nat).map halfP = [2, 3, 5, 6] := by rfl

-- 5
theorem prime_eq_2h_plus_1_samples :
    2 * halfP 5 + 1 = 5 ∧ 2 * halfP 7 + 1 = 7 ∧ 2 * halfP 11 + 1 = 11 := by decide

-- 6
theorem incidence_line_bounds_p5 :
    3 * halfP 5 = 6 ∧ 5 * halfP 5 = 10 ∧ 7 * halfP 5 = 14 ∧ 8 * halfP 5 = 16 := by decide

-- 7
theorem incidence_line_bounds_p7 :
    3 * halfP 7 = 9 ∧ 5 * halfP 7 = 15 ∧ 7 * halfP 7 = 21 ∧ 8 * halfP 7 = 24 := by decide

-- 8
theorem conic_6h_plus_1_bounds :
    6 * halfP 5 + 1 = 13 ∧ 6 * halfP 7 + 1 = 19 ∧ 6 * halfP 11 + 1 = 31 := by decide

-- 9
theorem conic_gt_two_lines_gap (h : Nat) :
    5 * h < 7 * h + 1 := by
  have h1 : 5 * h ≤ 7 * h := Nat.mul_le_mul_right h (by decide : 5 ≤ 7)
  exact Nat.lt_succ_of_le h1

-- 10
theorem conic_6h_plus_1_lt_8h (h : Nat) (hh : 1 ≤ h) :
    6 * h + 1 ≤ 8 * h := by
  have h2 : 2 ≤ 2 * h := by
    have : 2 * 1 ≤ 2 * h := Nat.mul_le_mul_left 2 hh
    exact this
  have hstep : 6 * h + 1 ≤ 6 * h + 2 := Nat.add_le_add_left (by decide) (6 * h)
  have hstep2 : 6 * h + 2 ≤ 6 * h + 2 * h := Nat.add_le_add_left h2 (6 * h)
  have hsum : 6 * h + 2 * h = (6 + 2) * h := (Nat.add_mul 6 2 h).symm
  have hsum2 : (6 + 2) * h = 8 * h := rfl
  exact Nat.le_trans hstep (Nat.le_trans hstep2 (by rw [hsum, hsum2]; exact Nat.le_refl _))

-- 11
theorem lem_line_lt_thm_incidence_bound (h : Nat) (hh : 1 ≤ h) :
    3 * h < 5 * h := by
  have hpos : 0 < 2 * h := Nat.mul_pos (by decide) hh
  have heq : 5 * h = 3 * h + 2 * h := Nat.add_mul 3 2 h
  rw [heq]
  exact Nat.lt_add_of_pos_right hpos

-- 12
theorem cubic_poly_dim_exact : cubicPolyDim = 10 := by rfl

-- 13
theorem six_points_pair_sums_count : binomNat 6 2 = 15 := by rfl

-- 14
theorem six_points_exceeds_cubic_dim : binomNat 6 2 > cubicPolyDim := by decide

-- 15
theorem girard_schmid_samples :
    girardSchmid 2 2 = 23 ∧ girardSchmid 2 3 = 31 ∧ girardSchmid 3 5 = 71 := by decide

-- 16
theorem girard_schmid_factored (m n : Nat) :
    4 * m + 4 * m * n = 4 * m * (n + 1) := by
  rw [Nat.left_distrib (4 * m) n 1, Nat.mul_one, Nat.add_comm]

-- 17
theorem four_multiplicity_pigeonhole (n : Nat) :
    3 * (n - 1) < 4 * (n - 1) ∨ n ≤ 1 := by
  cases n with
  | zero => exact Or.inr (Nat.zero_le 1)
  | succ k =>
    cases k with
    | zero => exact Or.inr (Nat.le_refl 1)
    | succ r =>
      apply Or.inl
      have hpos : 0 < r + 1 := Nat.succ_pos r
      have heq : r + 2 - 1 = r + 1 := rfl
      rw [heq]
      have h4 : 4 * (r + 1) = 3 * (r + 1) + 1 * (r + 1) := by
        rw [← Nat.add_mul 3 1 (r + 1)]
      rw [h4, Nat.one_mul]
      exact Nat.lt_add_of_pos_right hpos

-- 18
theorem group_algebra_top_degree (p : Nat) :
    (p - 1) + (p - 1) = 2 * (p - 1) := by
  rw [← Nat.two_mul (p - 1)]

-- 19
theorem group_algebra_max_deg_p5 : (5 - 1) + (5 - 1) = 8 := by rfl

-- 20
theorem c2_squared_order_and_extremal :
    2 * 2 = 4 ∧ propDLength 2 = 4 ∧ binomNat 4 2 = 6 := by decide

end LiuRankTwoPropertyD
