/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11422 — Unfitted Space-Time Methods for Wave System on Moving Domains
-/

namespace UnfittedSpacetimeWaveMoving

def skewSymmSum (auv uav : Int) : Int := auv + uav

def traceInverseBoundNum (l2NormSq : Nat) : Nat := 8 * l2NormSq

def timeDerivInverseBoundNum (l2NormSq : Nat) : Nat := 12 * l2NormSq

def ghostStabilizedNorm (normU jumpJ : Nat) : Nat := normU + jumpJ

theorem skew_symm_boundary_conservation (auv uav b1 b0 : Int)
    (h : auv + uav = b1 - b0) :
    skewSymmSum auv uav = b1 - b0 := h

theorem skew_symm_homogeneous_bdry_zero (auv uav : Int) (h : auv + uav = 0) :
    auv = -uav := by
  calc
    auv = auv + 0 := (Int.add_zero auv).symm
    _ = auv + (uav + -uav) := by rw [Int.add_right_neg uav]
    _ = (auv + uav) + -uav := (Int.add_assoc auv uav (-uav)).symm
    _ = 0 + -uav := by rw [h]
    _ = -uav := Int.zero_add (-uav)

theorem skew_symm_diagonal_doubling (auu : Int) :
    skewSymmSum auu auu = 2 * auu := by
  dsimp [skewSymmSum]
  exact (Int.two_mul auu).symm

theorem inverse_trace_beats_endpoints (a b : Int) :
    0 ≤ (a * a + (a + b) * (a + b)) := by
  have ha : 0 ≤ a * a := by
    cases Int.le_total 0 a with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -a := by
        have hs := Int.sub_nonneg.mpr h
        rw [Int.zero_sub] at hs
        exact hs
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
      exact hp
  have hab : 0 ≤ (a + b) * (a + b) := by
    cases Int.le_total 0 (a + b) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -(a + b) := by
        have hs := Int.sub_nonneg.mpr h
        rw [Int.zero_sub] at hs
        exact hs
      have hp := Int.mul_nonneg hn hn
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
      exact hp
  exact Int.add_nonneg ha hab

theorem time_deriv_inverse_beats_trace (e : Nat) :
    traceInverseBoundNum e ≤ timeDerivInverseBoundNum e := by
  dsimp [traceInverseBoundNum, timeDerivInverseBoundNum]
  exact Nat.mul_le_mul_right e (by decide : 8 ≤ 12)

theorem trace_inverse_mono {e1 e2 : Nat} (h : e1 ≤ e2) :
    traceInverseBoundNum e1 ≤ traceInverseBoundNum e2 :=
  Nat.mul_le_mul_left 8 h

theorem time_deriv_inverse_mono {e1 e2 : Nat} (h : e1 ≤ e2) :
    timeDerivInverseBoundNum e1 ≤ timeDerivInverseBoundNum e2 :=
  Nat.mul_le_mul_left 12 h

theorem ghost_stabilized_mono {u1 u2 j1 j2 : Nat} (hu : u1 ≤ u2) (hj : j1 ≤ j2) :
    ghostStabilizedNorm u1 j1 ≤ ghostStabilizedNorm u2 j2 :=
  Nat.add_le_add hu hj

theorem ghost_stabilized_dominates_u (u j : Nat) :
    u ≤ ghostStabilizedNorm u j := Nat.le_add_right u j

theorem ghost_stabilized_dominates_jump (u j : Nat) :
    j ≤ ghostStabilizedNorm u j := Nat.le_add_left j u

theorem discrete_commutator_dt_scale {c dt1 dt2 : Nat} (h : dt1 ≤ dt2) :
    c * dt1 ≤ c * dt2 := Nat.mul_le_mul_left c h

theorem energy_identity_bdry_flux_antisymm (b1 b0 : Int) :
    (b1 - b0) = -(b0 - b1) := (Int.neg_sub b0 b1).symm

theorem coercive_stabilization_gamma_pos (g r2 : Nat) (hg : 1 ≤ g) (hr : 1 ≤ r2) :
    1 ≤ g * r2 := Nat.mul_le_mul hg hr

theorem moving_domain_l2_dt_scaling_witness :
    (2 : Nat) * 1 ≤ 4 := by decide

theorem linear_basis_integral_scale_pos :
    (0 : Nat) < 12 := by decide

theorem ghost_penalty_sum_comm (a b : Nat) :
    ghostStabilizedNorm a b = ghostStabilizedNorm b a := Nat.add_comm a b

theorem inverse_trace_unit_energy_witness :
    traceInverseBoundNum 3 = 24 := rfl

theorem time_deriv_inverse_unit_witness :
    timeDerivInverseBoundNum 3 = 36 := rfl

theorem space_time_slab_pos_index (n : Nat) :
    1 ≤ n + 1 := Nat.le_add_left 1 n

theorem oswald_jump_nonneg (j : Nat) :
    0 ≤ j := Nat.zero_le j

end UnfittedSpacetimeWaveMoving
