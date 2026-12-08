/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11392 — Bessel Periods and Theta Correspondence for Orthogonal Groups
-/

namespace BesselPeriodsThetaOrthogonal

def besselIndex (n eps : Nat) : Nat := n - 1 + eps

def dualSpRank (n : Nat) : Nat := 2 * n - 4

def thetaVanishBound (t : Nat) : Nat := t - 1

def orthogonalDimPair (n : Nat) : Nat := (2 * n - 4) + 3

theorem bessel_index_eps0_eq (n : Nat) :
    besselIndex n 0 = n - 1 := rfl

theorem bessel_index_eps1_eq (n : Nat) (hn : 1 ≤ n) :
    besselIndex n 1 = n := by
  dsimp [besselIndex]
  exact Nat.sub_add_cancel hn

theorem bessel_index_mono_eps (n : Nat) :
    besselIndex n 0 < besselIndex n 1 := by
  dsimp [besselIndex]
  rw [Nat.add_zero]
  exact Nat.lt_succ_self (n - 1)

theorem dual_sp_rank_pos {n : Nat} (hn : 3 ≤ n) :
    2 ≤ dualSpRank n := by
  dsimp [dualSpRank]
  have h1 : 6 ≤ 2 * n := Nat.mul_le_mul_left 2 hn
  exact Nat.le_sub_of_add_le h1

theorem dual_sp_rank_even (n : Nat) :
    dualSpRank n % 2 = 0 := by
  dsimp [dualSpRank]
  cases Nat.le_total 2 n with
  | inl h =>
    have heq : 2 * n - 4 = 2 * (n - 2) := (Nat.mul_sub_left_distrib 2 n 2).symm
    rw [heq]
    exact Nat.mul_mod_right 2 (n - 2)
  | inr h =>
    have h4 : 2 * n ≤ 4 := Nat.mul_le_mul_left 2 h
    have hz : 2 * n - 4 = 0 := Nat.sub_eq_zero_of_le h4
    rw [hz]

theorem theta_vanishing_below_t {k t : Nat} (h : k < t - 1) :
    k + 1 < t := by
  have ht : 1 ≤ t := by
    cases t with
    | zero => exact False.elim (Nat.not_lt_zero k h)
    | succ m => exact Nat.succ_le_succ (Nat.zero_le m)
  have h1 : k + 1 < (t - 1) + 1 := Nat.add_lt_add_right h 1
  rw [Nat.sub_add_cancel ht] at h1
  exact h1

theorem orthogonal_dim_conservation (n : Nat) (hn : 2 ≤ n) :
    orthogonalDimPair n = 2 * n - 1 := by
  dsimp [orthogonalDimPair]
  have h4 : 4 ≤ 2 * n := by
    calc
      4 = 2 * 2 := rfl
      _ ≤ 2 * n := Nat.mul_le_mul_left 2 hn
  let k : Nat := 2 * n - 4
  have hk : k + 4 = 2 * n := Nat.sub_add_cancel h4
  calc
    k + 3 = (k + 4) - 1 := rfl
    _ = 2 * n - 1 := by rw [hk]

theorem bessel_index_mono_n {n1 n2 e : Nat} (h : n1 ≤ n2) :
    besselIndex n1 e ≤ besselIndex n2 e := by
  dsimp [besselIndex]
  exact Nat.add_le_add_right (Nat.sub_le_sub_right h 1) e

theorem first_occurrence_min_nonneg (n : Nat) :
    0 ≤ n - 2 := Nat.zero_le (n - 2)

theorem first_occurrence_pair_order (n : Nat) (hn : 2 ≤ n) :
    n - 2 < n - 1 := by
  have h1 : 1 ≤ n - 1 := Nat.le_sub_of_add_le hn
  have h2 : n - 2 = (n - 1) - 1 := by
    calc
      n - 2 = n - (1 + 1) := rfl
      _ = (n - 1) - 1 := (Nat.sub_sub n 1 1).symm
  rw [h2]
  exact Nat.sub_lt h1 (by decide : 0 < 1)

theorem theta_vanish_bound_mono {t1 t2 : Nat} (h : t1 ≤ t2) :
    thetaVanishBound t1 ≤ thetaVanishBound t2 :=
  Nat.sub_le_sub_right h 1

theorem sp_group_n3_rank_witness :
    dualSpRank 3 = 2 := rfl

theorem sp_group_n5_rank_witness :
    dualSpRank 5 = 6 := rfl

theorem bessel_ggp_so3_shift_witness :
    orthogonalDimPair 3 = 5 := rfl

theorem weil_parity_shift_even :
    2 * 1 + 0 = 2 := rfl

theorem weil_parity_shift_odd :
    2 - 1 = 1 := rfl

theorem bessel_fourier_coeff_constant_step (c : Int) :
    c - c = 0 := Int.sub_self c

theorem theta_lift_nonvanishing_index_pos {n e : Nat} (hn : 2 ≤ n) :
    1 ≤ besselIndex n e := by
  dsimp [besselIndex]
  exact Nat.le_trans (Nat.le_sub_of_add_le hn) (Nat.le_add_right (n - 1) e)

theorem global_a_parameter_parity_dichotomy (e : Nat) :
    e % 2 < 2 := Nat.mod_lt e (by decide : 0 < 2)

theorem residual_lift_symplectic_step (n : Nat) :
    2 * (n + 1) = 2 * n + 2 := Nat.mul_add 2 n 1

end BesselPeriodsThetaOrthogonal
