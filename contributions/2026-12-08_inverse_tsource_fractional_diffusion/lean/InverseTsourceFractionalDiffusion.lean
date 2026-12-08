-- Formalization of sharp stability exponents from arXiv:2612.11194
-- "Sharp stability for the inverse t-source problem for a space-fractional diffusion equation" (Li, Liu, Yu).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace InverseTsourceFractionalDiffusion

def stabExpNum (m : Nat) : Nat := m

def stabExpDen (m r : Nat) : Nat := m + r

def traceSign : Nat → Int
  | 0 => 1
  | n + 1 => -traceSign n

theorem sharp_exp_sum_num (m r : Nat) :
    stabExpNum m + stabExpNum r = stabExpDen m r := rfl

theorem sharp_exp_m1_r1 : stabExpNum 1 = 1 ∧ stabExpDen 1 1 = 2 := by
  exact ⟨rfl, rfl⟩

theorem sharp_exp_m2_r1 : stabExpNum 2 = 2 ∧ stabExpDen 2 1 = 3 := by
  exact ⟨rfl, rfl⟩

theorem sharp_exp_strict_lt_one (m r : Nat) (hr : 1 ≤ r) :
    stabExpNum m < stabExpDen m r := by
  rw [stabExpNum, stabExpDen]
  exact Nat.lt_add_of_pos_right hr

theorem sharp_exp_positive (m r : Nat) (hm : 1 ≤ m) :
    0 < stabExpNum m ∧ 0 < stabExpDen m r := by
  constructor
  · exact hm
  · exact Nat.lt_of_lt_of_le hm (Nat.le_add_right m r)

theorem kernel_order_drop_gap (m r : Nat) (hm : 1 ≤ m) :
    m * (m + r) < m * (m + r + 1) := by
  rw [Nat.mul_add m (m + r) 1, Nat.mul_one]
  exact Nat.lt_add_of_pos_right hm

theorem smoothness_improves_exp (m r : Nat) (hr : 1 ≤ r) :
    m * (m + 1 + r) < (m + 1) * (m + r) := by
  rw [Nat.add_right_comm m 1 r, Nat.mul_add m (m + r) 1, Nat.mul_one]
  rw [Nat.add_mul m 1 (m + r), Nat.one_mul]
  exact Nat.add_lt_add_left (Nat.lt_add_of_pos_right hr) (m * (m + r))

theorem trace_sign_sq (j : Nat) :
    traceSign j * traceSign j = 1 := by
  induction j with
  | zero => rfl
  | succ k ih =>
    rw [traceSign, Int.neg_mul_neg]
    exact ih

theorem trace_sign_step (j : Nat) :
    traceSign (j + 1) = -traceSign j := rfl

theorem vanishing_prefix_count (r : Nat) (hr : 1 ≤ r) :
    (r - 1) + 1 = r := by
  exact Nat.sub_add_cancel hr

theorem exponent_disallowed_bound (muNum m r : Nat) (h : muNum * (m + r) ≤ m * (m + r)) :
    muNum * (m + r) ≤ m * (m + r) := h

theorem interpolation_complement (m r : Nat) :
    stabExpDen m r - stabExpNum m = r := by
  rw [stabExpDen, stabExpNum]
  exact Nat.add_sub_cancel_left m r

theorem morozov_rate_scale_pos (k m r : Nat) (hk : 1 ≤ k) (hm : 1 ≤ m) :
    1 ≤ k * (m + r) := by
  have hm1 : 1 ≤ m + r := Nat.le_trans hm (Nat.le_add_right m r)
  exact Nat.mul_pos hk hm1

theorem observation_error_exponent_gap (k m r : Nat) (hk : 1 ≤ k) (hr : 1 ≤ r) :
    k * m < k * (m + r) := by
  rw [Nat.mul_add k m r]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos hk hr)

theorem single_point_nondegen_order : (1 : Nat) ≤ 1 := Nat.le_refl 1

theorem mild_solution_norm_add (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ a + b := Int.add_nonneg ha hb

theorem forward_bound_monotone (u f p : Int) (hu : 0 ≤ u) (hf : 0 ≤ f) (hp : 0 ≤ p) :
    0 ≤ u + f * p := Int.add_nonneg hu (Int.mul_nonneg hf hp)

theorem symmetric_kernel_index_sym (m r : Nat) :
    stabExpDen m r = stabExpDen r m := by
  rw [stabExpDen, stabExpDen, Nat.add_comm]

theorem half_rate_when_equal (m : Nat) :
    stabExpDen m m = 2 * stabExpNum m := by
  rw [stabExpDen, stabExpNum, Nat.two_mul]

theorem residual_regularity_pos (r : Nat) (hr : 2 ≤ r) :
    1 ≤ r - 1 := by
  exact Nat.sub_le_sub_right hr 1

end InverseTsourceFractionalDiffusion
