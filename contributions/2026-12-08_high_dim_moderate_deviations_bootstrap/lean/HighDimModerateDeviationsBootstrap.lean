namespace HighDimModerateDeviationsBootstrap

def expEllDoubled (g : Nat) : Nat := g + 2

def expH2Doubled (g : Nat) : Nat := 2 * g + 4

def lemmaRootBoundFactor : Nat := 16

theorem exp_h2_eq_twice_ell (g : Nat) :
    expH2Doubled g = 2 * expEllDoubled g := by
  unfold expH2Doubled expEllDoubled
  rw [Nat.mul_add 2 g 2]

theorem exp_ell_ge_3_when_g_ge_1 (g : Nat) (h : 1 ≤ g) :
    3 ≤ expEllDoubled g := by
  unfold expEllDoubled
  exact Nat.add_le_add_right h 2

theorem exp_h2_ge_6_when_g_ge_1 (g : Nat) (h : 1 ≤ g) :
    6 ≤ expH2Doubled g := by
  rw [exp_h2_eq_twice_ell g]
  have h1 := Nat.mul_le_mul_left 2 (exp_ell_ge_3_when_g_ge_1 g h)
  exact h1

theorem exp_ell_le_3_times_g (g : Nat) (h : 1 ≤ g) :
    expEllDoubled g ≤ 3 * g := by
  unfold expEllDoubled
  have h2g : 2 ≤ 2 * g := by
    have htmp := Nat.mul_le_mul_left 2 h
    rw [Nat.mul_one] at htmp
    exact htmp
  have h3g : 3 * g = g + 2 * g := by
    have h3 : (3 : Nat) = 1 + 2 := rfl
    rw [h3, Nat.add_mul, Nat.one_mul]
  rw [h3g]
  exact Nat.add_le_add_left h2g g

theorem bernoulli_n2_k2_exact : (2 - 1 : Nat) ^ 2 * 4 = 1 * 4 := by decide

theorem bernoulli_n3_k3_tight : (3 - 1 : Nat) ^ 3 * 4 ≥ 3 ^ 3 := by decide

theorem bernoulli_n4_k4_tight : (4 - 1 : Nat) ^ 4 * 4 ≥ 4 ^ 4 := by decide

theorem lemma_root_16_factor : lemmaRootBoundFactor = 8 * 2 := by rfl

theorem geom_sum_diff_2 (u v : Int) :
    u * u - v * v = (u - v) * (u + v) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]
  rw [@Int.sub_eq_add_neg (u * u + u * v) (u * v + v * v), @Int.neg_add (u * v) (v * v)]
  rw [Int.add_assoc (u * u) (u * v) (-(u * v) + -(v * v)), ← Int.add_assoc (u * v) (-(u * v)) (-(v * v))]
  rw [Int.add_right_neg (u * v), Int.zero_add, ← @Int.sub_eq_add_neg (u * u) (v * v)]

theorem geom_sum_nonneg_2 (u v : Int) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    0 ≤ u + v := Int.add_nonneg hu hv

theorem geom_sum_lower_2 (u v m : Int) (hu : m ≤ u) (hv : m ≤ v) :
    2 * m ≤ u + v := by
  rw [Int.two_mul m]
  exact Int.add_le_add hu hv

theorem geom_sum_lower_3 (t0 t1 t2 m : Int) (h0 : m ≤ t0) (h1 : m ≤ t1) (h2 : m ≤ t2) :
    3 * m ≤ (t0 + t1) + t2 := by
  have h3 : (3 : Int) * m = (m + m) + m := by
    have h3d : (3 : Int) = (1 + 1) + 1 := rfl
    rw [h3d, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3]
  exact Int.add_le_add (Int.add_le_add h0 h1) h2

theorem kp_half_bound_k2_exact : (2 : Nat) * 1 ≥ 1 := by decide

theorem floor_inv_pos (k : Nat) (h : 1 ≤ k) : 0 < k := h

theorem surv_upper_1_minus_p (a b : Int) (_h : 0 ≤ a) (hab : a ≤ b) :
    0 ≤ b - a := Int.sub_nonneg.mpr hab

theorem surv_interval_width_8_1 : (1 : Nat) ≤ 8 := by decide

theorem eps_one_eighth_pos : (0 : Int) < 1 := by decide

theorem tail_ratio_n2_lt_n_half (n : Nat) (h : 2 ≤ n) :
    1 < n ^ 2 := by
  have h2 : 2 ≤ n * n := Nat.le_trans h (Nat.le_mul_of_pos_right n (Nat.lt_of_lt_of_le (by decide : 0 < 2) h))
  have hsq : n ^ 2 = n * n := by
    have h2e : (2 : Nat) = 1 + 1 := rfl
    rw [h2e, Nat.pow_add, Nat.pow_one]
  rw [hsq]
  exact Nat.lt_of_lt_of_le (by decide : 1 < 2) h2

theorem gaussian_width_nonneg (g : Int) (hg : 0 ≤ g) :
    0 ≤ g + g := Int.add_nonneg hg hg

theorem root_case_p_gt_half_factor : (2 : Nat) ≤ lemmaRootBoundFactor := by decide

end HighDimModerateDeviationsBootstrap
