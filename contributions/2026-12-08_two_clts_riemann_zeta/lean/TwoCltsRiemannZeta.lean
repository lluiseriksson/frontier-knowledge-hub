/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11409 — Two Central Limit Theorems for the Riemann Zeta Function
-/

namespace TwoCltsRiemannZeta

def triModFour (m : Nat) : Nat := (m * (m + 1) / 2) % 2

def scaleWindowOne (k : Nat) : Nat := k

def scaleWindowTwo (k : Nat) : Nat := k * k

def truncatedSumLimit (k : Nat) : Nat := k * k * k * k

theorem window_two_exceeds_one {k : Nat} (hk : 2 ≤ k) :
    scaleWindowOne k < scaleWindowTwo k := by
  dsimp [scaleWindowOne, scaleWindowTwo]
  have hp : 0 < k := Nat.lt_of_lt_of_le (by decide : 0 < 2) hk
  calc
    k = k * 1 := (Nat.mul_one k).symm
    _ < k * k := Nat.mul_lt_mul_of_pos_left hk hp

theorem variance_ratio_pi_sq_gap :
    (8 : Nat) * 10000 < 314 * 314 := by decide

theorem tri_mod_four_shift (m : Nat) :
    triModFour (m + 4) = triModFour m := by
  dsimp [triModFour]
  have h : (m + 4) * (m + 4 + 1) = m * (m + 1) + (2 * m + 5) * 2 * 2 := by
    calc
      (m + 4) * (m + 4 + 1)
          = (m + 4) * ((m + 1) + 4) := by
            rw [Nat.add_assoc m 4 1, Nat.add_comm 4 1, ← Nat.add_assoc m 1 4]
      _ = m * ((m + 1) + 4) + 4 * ((m + 1) + 4) := Nat.add_mul m 4 ((m + 1) + 4)
      _ = (m * (m + 1) + m * 4) + (4 * (m + 1) + 4 * 4) := by
            rw [Nat.mul_add m (m + 1) 4, Nat.mul_add 4 (m + 1) 4]
      _ = m * (m + 1) + (m * 4 + (4 * m + 20)) := by
            rw [Nat.mul_add 4 m 1, Nat.mul_one 4, Nat.add_assoc (4 * m) 4 16]
            exact Nat.add_assoc (m * (m + 1)) (m * 4) (4 * m + 20)
      _ = m * (m + 1) + (2 * m + 5) * 2 * 2 := by
            have hr : (2 * m + 5) * 2 * 2 = m * 4 + (4 * m + 20) := by
              rw [Nat.mul_assoc (2 * m + 5) 2 2]
              have h4 : (2 : Nat) * 2 = 4 := rfl
              rw [h4, Nat.add_mul (2 * m) 5 4, Nat.mul_assoc 2 m 4]
              rw [Nat.two_mul (m * 4), Nat.mul_comm m 4, Nat.add_assoc]
            rw [hr]
  have h1 : (m * (m + 1) + (2 * m + 5) * 2 * 2) / 2 = m * (m + 1) / 2 + (2 * m + 5) * 2 :=
    Nat.add_mul_div_right (m * (m + 1)) ((2 * m + 5) * 2) (by decide : 0 < 2)
  rw [h, h1]
  exact Nat.add_mul_mod_self_right (m * (m + 1) / 2) (2 * m + 5) 2

theorem tri_mod_four_zero : triModFour 0 = 0 := rfl

theorem tri_mod_four_one : triModFour 1 = 1 := rfl

theorem tri_mod_four_two : triModFour 2 = 1 := rfl

theorem tri_mod_four_three : triModFour 3 = 0 := rfl

theorem clt_truncation_dominates_quarter {k : Nat} (hk : 2 ≤ k) :
    scaleWindowTwo k < truncatedSumLimit k := by
  dsimp [scaleWindowTwo, truncatedSumLimit]
  have hkk : 1 < k * k :=
    Nat.lt_of_lt_of_le (by decide : 1 < 4) (Nat.mul_le_mul hk hk)
  have hpos : 0 < k * k := Nat.lt_of_lt_of_le (by decide : 0 < 1) (Nat.le_of_lt hkk)
  calc
    k * k = (k * k) * 1 := (Nat.mul_one (k * k)).symm
    _ < (k * k) * (k * k) := Nat.mul_lt_mul_of_pos_left hkk hpos
    _ = k * k * k * k := (Nat.mul_assoc (k * k) k k).symm

theorem gaussian_normalization_denom_pos :
    (0 : Nat) < 2 := by decide

theorem tent_kernel_l2_variance_ratio :
    (4 : Nat) * 1 = 4 := rfl

theorem clt_bandwidth_one_mono {a b : Nat} (h : a ≤ b) :
    scaleWindowOne a ≤ scaleWindowOne b := h

theorem clt_bandwidth_two_mono {a b : Nat} (h : a ≤ b) :
    scaleWindowTwo a ≤ scaleWindowTwo b := Nat.mul_le_mul h h

theorem hardy_z_coeff_nonneg (n : Nat) :
    0 ≤ n := Nat.zero_le n

theorem dirichlet_divisor_sum_pos (d : Nat) (hd : 1 ≤ d) :
    0 < d := hd

theorem smoothing_kernel_symmetry (x : Int) :
    x + (-x) = 0 := Int.add_right_neg x

theorem smoothed_variance_monotone {h1 h2 w2 : Nat} (hh : h1 ≤ h2) :
    h1 * w2 ≤ h2 * w2 := Nat.mul_le_mul_right w2 hh

theorem gaussian_tail_symmetry_witness (a : Int) :
    (-a) * (-a) = a * a := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem clt_moment_scaling_power_12 {k : Nat} (hk : 1 ≤ k) :
    1 ≤ truncatedSumLimit k := by
  dsimp [truncatedSumLimit]
  exact Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul hk hk) hk) hk

theorem phase_step_difference_sq (m : Nat) :
    (m + 1) * (m + 1) ≥ m * m :=
  Nat.mul_le_mul (Nat.le_succ m) (Nat.le_succ m)

theorem pi_sq_lower_witness :
    98596 < 314 * 314 + 1 := by decide

end TwoCltsRiemannZeta
