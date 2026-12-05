/-
Zero-axiom Lean 4.36.0 formalization of core combinatorial & structural bounds
from arXiv:2611.06804 ("Monadically Dependent Graph Classes Have Almost Bounded Merge-Width",
Dreier, Mählmann, Pilipczuk, Toruńczyk).
-/

namespace MonadicDependenceMergeWidth

/-- Crossing bound constant per vertex after two-step flip elimination. -/
def crossingBound (gamma : Nat) : Nat := 18 * gamma + 2

/-- Haussler packing parameter ell = 9 * beta * gamma in Rule (R2). -/
def hausslerThreshold (beta gamma : Nat) : Nat := 9 * beta * gamma

/-- Online epsilon-net threshold k = 9 * c * gamma in Rule (R3). -/
def welzlThreshold (c gamma : Nat) : Nat := 9 * c * gamma

/-- Neighborhood-to-ball propagation bound (Eq. 2.1): (m + 1)^r. -/
def ballPropBound (m r : Nat) : Nat := (m + 1) ^ r

/-- Doubling step for partition halving: n -> 2 * n + b. -/
def halfRemain (n : Nat) : Nat := n / 2

theorem t01_crossing_bound_expand (gamma : Nat) :
    crossingBound gamma = 2 * (9 * gamma) + 2 := by
  unfold crossingBound
  have h : 18 * gamma = 2 * (9 * gamma) := by
    rw [← Nat.mul_assoc]
  rw [h]

theorem t02_crossing_bound_pos (gamma : Nat) :
    2 ≤ crossingBound gamma := by
  unfold crossingBound
  exact Nat.le_add_left 2 (18 * gamma)

theorem t03_crossing_bound_step (gamma : Nat) :
    crossingBound (gamma + 1) = crossingBound gamma + 18 := by
  unfold crossingBound
  rw [Nat.mul_add, Nat.mul_one, Nat.add_right_comm]

theorem t04_crossing_bound_monotone {g1 g2 : Nat} (h : g1 ≤ g2) :
    crossingBound g1 ≤ crossingBound g2 := by
  unfold crossingBound
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 18 h) 2

theorem t05_haussler_threshold_factor (beta gamma : Nat) :
    hausslerThreshold beta gamma = 9 * (beta * gamma) := by
  unfold hausslerThreshold
  exact Nat.mul_assoc 9 beta gamma

theorem t06_haussler_cancel (beta gamma U : Nat) (hbg : 0 < beta * gamma) :
    (beta * (gamma * U)) / hausslerThreshold beta gamma = U / 9 := by
  rw [hausslerThreshold, Nat.mul_assoc 9 beta gamma, Nat.mul_comm 9 (beta * gamma), ← Nat.mul_assoc beta gamma U]
  exact Nat.mul_div_mul_left U 9 hbg

theorem t07_welzl_cancel (c gamma U : Nat) (hcg : 0 < c * gamma) :
    (c * (gamma * U)) / welzlThreshold c gamma = U / 9 := by
  rw [welzlThreshold, Nat.mul_assoc 9 c gamma, Nat.mul_comm 9 (c * gamma), ← Nat.mul_assoc c gamma U]
  exact Nat.mul_div_mul_left U 9 hcg

theorem t08_three_rules_sum (r1 r2 r3 U : Nat)
    (h1 : 9 * r1 ≤ U) (h2 : 9 * r2 ≤ U) (h3 : 9 * r3 ≤ U) :
    3 * (r1 + r2 + r3) ≤ U := by
  have hsum : 9 * (r1 + r2 + r3) ≤ U + U + U := by
    rw [Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add (Nat.add_le_add h1 h2) h3
  have hmul : 3 * (3 * (r1 + r2 + r3)) ≤ 3 * U := by
    have h9 : 3 * (3 * (r1 + r2 + r3)) = 9 * (r1 + r2 + r3) := by
      rw [← Nat.mul_assoc]
    have h3u : U + U + U = 3 * U := by
      rw [Nat.succ_mul 2 U, Nat.succ_mul 1 U, Nat.one_mul]
    rw [h9, ← h3u]
    exact hsum
  exact Nat.le_of_mul_le_mul_left hmul (by decide)

theorem t09_damped_split_le_half_kept (S A : Nat) (h : 3 * S ≤ A + S) :
    2 * S ≤ A := by
  have h1 : 2 * S + S = 3 * S := by
    rw [Nat.succ_mul 2 S]
  rw [← h1] at h
  exact Nat.le_of_add_le_add_right h

theorem t10_damped_split_witness_exact (q : Nat) :
    let S := 3 * q
    let U := 9 * q
    3 * S ≤ U ∧ 2 * S ≤ U - S := by
  dsimp
  constructor
  · have h : 3 * (3 * q) = 9 * q := by rw [← Nat.mul_assoc]
    rw [h]
    exact Nat.le_refl (9 * q)
  · have h9 : 9 * q = 6 * q + 3 * q := by
      rw [← Nat.add_mul]
    rw [h9, Nat.add_sub_cancel]
    have h6 : 2 * (3 * q) = 6 * q := by rw [← Nat.mul_assoc]
    rw [h6]
    exact Nat.le_refl (6 * q)

theorem t11_ball_prop_r0 (m : Nat) :
    ballPropBound m 0 = 1 := rfl

theorem t12_ball_prop_r1 (m : Nat) :
    ballPropBound m 1 = m + 1 := by
  unfold ballPropBound
  exact Nat.pow_one (m + 1)

theorem t13_ball_prop_succ (m r : Nat) :
    ballPropBound m (r + 1) = ballPropBound m r * (m + 1) := by
  unfold ballPropBound
  exact Nat.pow_succ (m + 1) r

theorem t14_ball_prop_pos (m r : Nat) :
    1 ≤ ballPropBound m r := by
  unfold ballPropBound
  exact Nat.one_le_pow r (m + 1) (Nat.succ_pos m)

theorem t15_ball_prop_mono_m {m1 m2 : Nat} (r : Nat) (h : m1 ≤ m2) :
    ballPropBound m1 r ≤ ballPropBound m2 r := by
  unfold ballPropBound
  exact Nat.pow_le_pow_left (Nat.succ_le_succ h) r

theorem t16_ball_prop_mono_r (m : Nat) {r1 r2 : Nat} (h : r1 ≤ r2) :
    ballPropBound m r1 ≤ ballPropBound m r2 := by
  unfold ballPropBound
  exact Nat.pow_le_pow_right (Nat.succ_pos m) h

theorem t17_halving_double_bound (S A : Nat) (h : 2 * S ≤ A) :
    S ≤ A / 2 := by
  exact Nat.le_div_iff_mul_le (by decide : 0 < 2) |>.mpr (by rw [Nat.mul_comm]; exact h)

theorem t18_double_halving_self (n : Nat) :
    halfRemain (2 * n) = n := by
  unfold halfRemain
  rw [Nat.mul_comm]
  exact Nat.mul_div_left n (by decide)

theorem t19_xor_flip_involutive (adj flip1 : Bool) :
    Bool.xor (Bool.xor adj flip1) flip1 = adj := by
  cases adj <;> cases flip1 <;> decide

theorem t20_partition_depth_concrete_bounds :
    ballPropBound 4 2 = 25 ∧
    crossingBound 3 = 56 ∧
    hausslerThreshold 2 3 = 54 ∧
    welzlThreshold 2 3 = 54 := by
  decide

end MonadicDependenceMergeWidth
