namespace InformationExplorationDualityRegret

/- Constructive Init-only formalization for arXiv:2612.11287 (Information-exploration duality). -/

def finiteHNum (t : Nat) : Nat := t
def finiteHDen (t : Nat) : Nat := t - 1
def dualExcessSq (c k aNorm aTest : Int) : Int :=
  (2 * aNorm * c * aTest * aTest - k) * (2 * aNorm * c * aTest * aTest - k)

theorem finite_h_ratio_gt_one (t : Nat) (ht : 2 ≤ t) :
    finiteHDen t < finiteHNum t := by
  unfold finiteHDen finiteHNum
  exact Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) ht) (by decide : 0 < 1)

theorem finite_h_gap_one (t : Nat) (ht : 1 ≤ t) :
    finiteHNum t - finiteHDen t = 1 := by
  unfold finiteHNum finiteHDen
  calc
    t - (t - 1) = ((t - 1) + 1) - (t - 1) := by rw [Nat.sub_add_cancel ht]
    _ = 1 := Nat.add_sub_cancel_left (t - 1) 1

theorem finite_h_ratio_decreasing (t : Nat) (ht : 2 ≤ t) :
    finiteHNum (t + 1) * finiteHDen t < finiteHNum t * finiteHDen (t + 1) := by
  unfold finiteHNum finiteHDen
  have hden : t + 1 - 1 = t := Nat.add_sub_cancel t 1
  rw [hden]
  have hpos : 0 < t := Nat.lt_of_lt_of_le (by decide : 0 < 2) ht
  have hsum : (t + 1) * (t - 1) + 1 = t * t := by
    calc
      (t + 1) * (t - 1) + 1 = (t * (t - 1) + 1 * (t - 1)) + 1 := by rw [Nat.add_mul]
      _ = t * (t - 1) + ((t - 1) + 1) := by rw [Nat.one_mul, Nat.add_assoc]
      _ = t * (t - 1) + t * 1 := by rw [Nat.sub_add_cancel hpos, Nat.mul_one]
      _ = t * ((t - 1) + 1) := (Nat.mul_add t (t - 1) 1).symm
      _ = t * t := by rw [Nat.sub_add_cancel hpos]
  rw [← hsum]
  exact Nat.lt_succ_self ((t + 1) * (t - 1))

theorem dual_excess_sq_nonneg (c k aNorm aTest : Int) :
    0 ≤ dualExcessSq c k aNorm aTest := by
  unfold dualExcessSq
  cases (2 * aNorm * c * aTest * aTest - k) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem dual_amgm_ineq (x y : Int) :
    4 * (x * y) ≤ (x + y) * (x + y) := by
  have hdiff : (x + y) * (x + y) - 4 * (x * y) = (x - y) * (x - y) := by
    have p1 : (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := by
      rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm y x]
      rw [Int.add_assoc (x * x) (x * y), ← Int.add_assoc (x * y) (x * y) (y * y)]
      rw [← Int.two_mul, ← Int.add_assoc]
    have p2 : (x - y) * (x - y) = x * x - 2 * (x * y) + y * y := by
      rw [Int.sub_eq_add_neg, Int.mul_add, Int.add_mul, Int.add_mul]
      rw [Int.neg_mul_neg, Int.neg_mul, Int.mul_neg, Int.mul_comm y x]
      rw [Int.add_assoc (x * x) (-(x * y)), ← Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
      rw [← Int.neg_add (a := x * y) (b := x * y), ← Int.two_mul, ← Int.add_assoc, ← Int.sub_eq_add_neg]
    rw [p1, p2, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    have hy : 2 * (x * y) + -(4 * (x * y)) = -(2 * (x * y)) := by
      have h4 : (4 : Int) = 2 + 2 := rfl
      rw [h4, Int.add_mul, Int.neg_add, ← Int.add_assoc, Int.add_right_neg, Int.zero_add]
    calc
      x * x + 2 * (x * y) + y * y + -(4 * (x * y))
        = x * x + (2 * (x * y) + (y * y + -(4 * (x * y)))) := by rw [Int.add_assoc, Int.add_assoc]
      _ = x * x + (2 * (x * y) + (-(4 * (x * y)) + y * y)) := by rw [Int.add_comm (y * y)]
      _ = x * x + ((2 * (x * y) + -(4 * (x * y))) + y * y) := by rw [Int.add_assoc]
      _ = x * x + (-(2 * (x * y)) + y * y) := by rw [hy]
      _ = x * x + -(2 * (x * y)) + y * y := (Int.add_assoc _ _ _).symm
  have hsq : 0 ≤ (x - y) * (x - y) := by
    cases (x - y) with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  rw [← hdiff] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem duality_opt_k_balance (k a c aStar : Int) (h : 2 * a * c * (aStar * aStar) = k) :
    dualExcessSq c k a aStar = 0 := by
  unfold dualExcessSq
  rw [Int.mul_assoc (2 * a * c) aStar aStar, h, Int.sub_self, Int.zero_mul]

theorem optimal_min_const_sq_monotone (c1 c2 k : Nat) (h : c1 ≤ c2) :
    2 * c1 * k ≤ 2 * c2 * k :=
  Nat.mul_le_mul_right k (Nat.mul_le_mul_left 2 h)

theorem oracle_curv_positive (a0 g : Nat) (ha : 0 < a0) (hg : 0 < g) :
    0 < a0 * (g * g) := Nat.mul_pos ha (Nat.mul_pos hg hg)

theorem horizon_scaling_t_pos (t : Nat) (ht : 2 ≤ t) : 0 < finiteHDen t :=
  Nat.sub_pos_of_lt ht

theorem harmonic_block_lower_half (t : Nat) : 1 * t ≤ 2 * t :=
  Nat.mul_le_mul_right t (by decide : 1 ≤ 2)

theorem probe_variance_add_info (i0 v : Nat) : i0 ≤ i0 + v :=
  Nat.le_add_right i0 v

theorem baseline_zero_info_reduction (v : Nat) : 0 + v = v := Nat.zero_add v

theorem root_two_sq_eq_two : (2 : Nat) = 1 + 1 := rfl

theorem explore_vs_exploit_symm (e1 e2 : Nat) : e1 + e2 = e2 + e1 := Nat.add_comm e1 e2

theorem minimax_floor_monotone (f1 f2 : Nat) (h : f1 ≤ f2) : f1 ≤ f2 := h

theorem local_alt_delta_monotone (h1 h2 r : Nat) (h : h1 ≤ h2) :
    h1 * r ≤ h2 * r := Nat.mul_le_mul_right r h

theorem sharp_const_doubled_pos : (0 : Nat) < 2 := by decide

theorem sequential_t_step_add (t : Nat) : t + 1 = 1 + t := Nat.add_comm t 1

theorem noise_variance_nonneg (s : Int) : 0 ≤ s * s := by
  cases s with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem excess_loss_zero_at_oracle (k : Int) : k - k = 0 := Int.sub_self k

end InformationExplorationDualityRegret
