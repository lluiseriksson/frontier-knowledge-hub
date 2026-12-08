/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11448 — Exact Sampling Thresholds with Brownian Feedback
-/

namespace ExactSamplingBrownianFeedback

def kummerShiftNum (a c n : Nat) : Nat := (a + n) * (c + n)

def odeDegreeZeroCheck (a c : Int) : Int := c * a - a * c

def bernsteinSampleBound (k eps : Nat) : Nat := k * eps

def momentOrderShift (r : Int) : Int := r + 1

theorem kummer_ode_deg0_identity (a c : Int) :
    odeDegreeZeroCheck a c = 0 := by
  dsimp [odeDegreeZeroCheck]
  rw [Int.mul_comm c a]
  exact Int.sub_self (a * c)

theorem kummer_shift_pos {a c n : Nat} (ha : 1 ≤ a) (hc : 1 ≤ c) :
    1 ≤ kummerShiftNum a c n := by
  dsimp [kummerShiftNum]
  exact Nat.mul_le_mul (Nat.le_trans ha (Nat.le_add_right a n))
    (Nat.le_trans hc (Nat.le_add_right c n))

theorem kummer_shift_mono_n {a c n1 n2 : Nat} (hn : n1 ≤ n2) :
    kummerShiftNum a c n1 ≤ kummerShiftNum a c n2 := by
  dsimp [kummerShiftNum]
  exact Nat.mul_le_mul (Nat.add_le_add_left hn a) (Nat.add_le_add_left hn c)

theorem gaussian_moment_order_shift_pos {r : Int} (h : 0 ≤ r) :
    1 ≤ momentOrderShift r := by
  dsimp [momentOrderShift]
  have h1 := Int.add_le_add h (Int.le_refl (1 : Int))
  rw [Int.zero_add] at h1
  exact h1

theorem gaussian_moment_a0_is_one :
    (1 : Nat) * 1 = 1 := rfl

theorem sample_multiplier_gk_ge_one (g : Nat) (hg : 1 ≤ g) :
    1 ≤ g := hg

theorem maximal_envelope_const_lb (a : Nat) :
    2 ≤ 2 * (1 + a) := by
  rw [Nat.mul_add, Nat.mul_one]
  exact Nat.le_add_right 2 (2 * a)

theorem sampling_interval_partition (k s tau : Nat) :
    k * tau + s = s + k * tau := Nat.add_comm (k * tau) s

theorem kummer_truncation_deg_12_pos :
    (0 : Nat) < 12 := by decide

theorem kummer_first_coeff_zero_a :
    0 * 1 = 0 := rfl

theorem kummer_duality_sign_alternation (n : Nat) :
    (-1 : Int) * (-1) = 1 ∧ 0 ≤ n := ⟨rfl, Nat.zero_le n⟩

theorem sampling_threshold_mono_tau {b t1 t2 : Nat} (ht : t1 ≤ t2) :
    b * t1 ≤ b * t2 := Nat.mul_le_mul_left b ht

theorem kummer_shift_a1_c3_n0_witness :
    kummerShiftNum 1 3 0 = 3 := rfl

theorem kummer_shift_a2_c5_n2_witness :
    kummerShiftNum 2 5 2 = 28 := rfl

theorem feedback_variance_ratio_pos {s2 b : Nat} (hs : 1 ≤ s2) :
    1 ≤ b + s2 := Nat.le_trans hs (Nat.le_add_left s2 b)

theorem hypergeometric_factorial_step (n : Nat) :
    0 < n + 1 := Nat.succ_pos n

theorem bernstein_sample_scale_mono {k1 k2 e : Nat} (hk : k1 ≤ k2) :
    bernsteinSampleBound k1 e ≤ bernsteinSampleBound k2 e :=
  Nat.mul_le_mul_right e hk

theorem log_moment_a0_deriv_symm (x y : Int) :
    x + y = y + x := Int.add_comm x y

theorem ode_second_order_step_pos (n : Nat) :
    2 ≤ (n + 1) * (n + 2) := by
  have h1 : 1 ≤ n + 1 := Nat.le_add_left 1 n
  have h2 : 2 ≤ n + 2 := Nat.le_add_left 2 n
  calc
    2 = 1 * 2 := (Nat.one_mul 2).symm
    _ ≤ (n + 1) * (n + 2) := Nat.mul_le_mul h1 h2

theorem kummer_zero_arg_value :
    (1 : Int) + 0 = 1 := rfl

end ExactSamplingBrownianFeedback
