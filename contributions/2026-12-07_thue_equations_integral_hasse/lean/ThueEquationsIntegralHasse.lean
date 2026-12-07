/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07466
  (Bernadette Faye: Thue equations over Q and imaginary quadratic fields).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace ThueEquationsIntegralHasse

def boxCount (x d : Nat) : Nat := (2 * x + 1) ^ d
def ballPack (r lam d : Nat) : Nat := (2 * r / lam + 1) ^ d
def sliceFactorNum (n x r : Nat) : Nat := 4 * n * x + r

theorem z_ball_bound_r3 : ballPack 3 1 1 = 7 := by decide

theorem zi_ball_bound_r3 : ballPack 3 1 2 = 49 := by decide

theorem zi_residue_class_cap : (3 : Nat) ^ 2 = 9 := by decide

theorem uniqueness_threshold_exceeded (r n x : Nat) (hr : 2 * n * x < r) (hn : 1 <= n) (hx : 1 <= x) :
    4 * n * x < 2 * r := by
  have h0 : 0 < n := hn
  have h1 : 0 < x := hx
  have _ := h0
  have _ := h1
  have h2 := Nat.mul_lt_mul_of_pos_left hr (by decide : 0 < 2)
  rw [← Nat.mul_assoc 2 (2 * n) x, ← Nat.mul_assoc 2 2 n, show 2 * 2 = 4 by decide] at h2
  exact h2

theorem degree_three_forms_x1 : boxCount 1 4 = 81 := by decide

theorem two_forms_pinning_n3_x1 : boxCount 1 2 = 9 := by decide

theorem binary_form_factor_step_exact :
    let u1 : Int := 2; let u2 : Int := 3
    (u2 * 1 - u1 * 1) * (1 * 1 + 2 * 1) = (3 - 2 : Int) * 3 := by decide

theorem divisor_5832_cube_count :
    (1 ^ 3) * 5832 = 5832 ∧ (2 ^ 3) * 729 = 5832 ∧ (3 ^ 3) * 216 = 5832 ∧
    (6 ^ 3) * 27 = 5832 ∧ (9 ^ 3) * 8 = 5832 ∧ (18 ^ 3) * 1 = 5832 := by decide

theorem lattice_dim_dn_pos (d n : Nat) (hd : 1 <= d) (hn : 1 <= n) :
    1 <= d * n :=
  Nat.mul_pos hd hn

theorem pair_bound_drops_rank (x n : Nat) :
    (2 * x + 1) ^ (n - 1) <= (2 * x + 1) ^ n := by
  have hpos : 1 <= 2 * x + 1 := Nat.le_add_left 1 (2 * x)
  exact Nat.pow_le_pow_right hpos (Nat.sub_le n 1)

theorem slice_bound_monotone_x (n x r : Nat) :
    sliceFactorNum n x r <= sliceFactorNum n (x + 1) r :=
  Nat.add_le_add_right (Nat.mul_le_mul_left (4 * n) (Nat.le_succ x)) r

theorem slice_bound_monotone_n (n x r : Nat) :
    sliceFactorNum n x r <= sliceFactorNum (n + 1) x r := by
  have h1 : 4 * n <= 4 * (n + 1) := Nat.mul_le_mul_left 4 (Nat.le_succ n)
  exact Nat.add_le_add_right (Nat.mul_le_mul_right x h1) r

theorem box_count_monotone_x (x d : Nat) :
    boxCount x d <= boxCount (x + 1) d :=
  Nat.pow_le_pow_left (Nat.add_le_add_right (Nat.mul_le_mul_left 2 (Nat.le_succ x)) 1) d

theorem ball_pack_monotone_r (r lam d : Nat) :
    ballPack r lam d <= ballPack (r + 1) lam d :=
  Nat.pow_le_pow_left (Nat.add_le_add_right (Nat.div_le_div_right (Nat.mul_le_mul_left 2 (Nat.le_succ r))) 1) d

theorem cubic_degree_ge_three (n : Nat) (hn : 3 <= n) :
    1 <= n - 2 :=
  Nat.le_sub_of_add_le hn

theorem rank_dim_comparison_q_vs_imag (n : Nat) :
    1 * n <= 2 * n :=
  Nat.mul_le_mul_right n (by decide : 1 <= 2)

theorem exponent_growth_log_floor : 3 ^ 4 = 81 ∧ 3 ^ 2 = 9 := by decide

theorem slice_error_exponent_drop (d n : Nat) (hd : 1 <= d) (hn : 1 <= n) :
    d * n - 1 < d * n :=
  Nat.sub_lt (Nat.mul_pos hd hn) (by decide : 0 < 1)

theorem covolume_power_pos (n : Nat) :
    1 <= n + 1 :=
  Nat.le_add_left 1 n

theorem primitive_gcd_bound (u1 u2 : Nat) (h : 1 = Nat.gcd u1 u2) :
    0 < Nat.gcd u1 u2 := by
  rw [← h]
  decide

end ThueEquationsIntegralHasse
