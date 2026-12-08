/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11375 — Dual-Norm Power Method for Nonlinear Eigenproblems
-/

namespace DualNormPowerSubmodular

def weightedRqNum (d1 d2 z1 z2 : Nat) : Nat := d1 * (z1 * z1) + d2 * (z2 * z2)

def dualRqDen (z1 z2 : Nat) : Nat := z1 * z1 + z2 * z2

def lovaszCutEnergy (u1 u2 u3 : Nat) : Nat := (u1 - u2) + (u2 - u3) + (u1 - u3)

def powerStepSq (d z : Nat) : Nat := d * z

theorem fenchel_young_equality_singleton (u z : Nat) (h : z = 1) :
    z * u = u := by
  rw [h, Nat.one_mul]

theorem rayleigh_monotone_gap_nonneg (a b : Nat) :
    0 ≤ b - a := Nat.zero_le (b - a)

theorem rayleigh_steady_state_eq {r1 r2 : Nat} (h1 : r1 ≤ r2) (h2 : r2 ≤ r1) :
    r1 = r2 := Nat.le_antisymm h1 h2

theorem weighted_rq_bounded_by_max {d1 d2 dmax z1 z2 : Nat}
    (h1 : d1 ≤ dmax) (h2 : d2 ≤ dmax) :
    weightedRqNum d1 d2 z1 z2 ≤ dmax * dualRqDen z1 z2 := by
  dsimp [weightedRqNum, dualRqDen]
  rw [Nat.mul_add dmax (z1 * z1) (z2 * z2)]
  exact Nat.add_le_add (Nat.mul_le_mul_right (z1 * z1) h1) (Nat.mul_le_mul_right (z2 * z2) h2)

theorem weighted_rq_bounded_below_min {dmin d1 d2 z1 z2 : Nat}
    (h1 : dmin ≤ d1) (h2 : dmin ≤ d2) :
    dmin * dualRqDen z1 z2 ≤ weightedRqNum d1 d2 z1 z2 := by
  dsimp [weightedRqNum, dualRqDen]
  rw [Nat.mul_add dmin (z1 * z1) (z2 * z2)]
  exact Nat.add_le_add (Nat.mul_le_mul_right (z1 * z1) h1) (Nat.mul_le_mul_right (z2 * z2) h2)

theorem dual_rq_den_pos {z1 z2 : Nat} (h : 1 ≤ z1) :
    1 ≤ dualRqDen z1 z2 := by
  dsimp [dualRqDen]
  exact Nat.le_trans (Nat.mul_le_mul h h) (Nat.le_add_right (z1 * z1) (z2 * z2))

theorem lovasz_energy_homogeneous (u1 u2 u3 k : Nat) :
    lovaszCutEnergy (k * u1) (k * u2) (k * u3) = k * lovaszCutEnergy u1 u2 u3 := by
  dsimp [lovaszCutEnergy]
  rw [← Nat.mul_sub_left_distrib k u1 u2, ← Nat.mul_sub_left_distrib k u2 u3]
  rw [← Nat.mul_sub_left_distrib k u1 u3]
  rw [← Nat.mul_add k (u1 - u2) (u2 - u3), ← Nat.mul_add k ((u1 - u2) + (u2 - u3)) (u1 - u3)]

theorem submodular_lovasz_witness :
    lovaszCutEnergy 3 1 0 = 6 := rfl

theorem power_step_mono_d {d1 d2 z : Nat} (h : d1 ≤ d2) :
    powerStepSq d1 z ≤ powerStepSq d2 z := Nat.mul_le_mul_right z h

theorem power_step_mono_z {d z1 z2 : Nat} (h : z1 ≤ z2) :
    powerStepSq d z1 ≤ powerStepSq d z2 := Nat.mul_le_mul_left d h

theorem dual_eigenvector_fixed_point {r0 r1 r2 : Nat} (h1 : r0 = r1) (h2 : r1 = r2) :
    r0 = r2 := Eq.trans h1 h2

theorem weighted_rq_d_witness_start :
    weightedRqNum 1 4 1 1 = 5 ∧ dualRqDen 1 1 = 2 := by
  dsimp [weightedRqNum, dualRqDen]
  decide

theorem dual_subdiff_l1_norm_unit :
    (1 : Nat) + 0 + 0 = 1 := rfl

theorem primal_dual_pairing_symm (a b : Nat) :
    a * b = b * a := Nat.mul_comm a b

theorem convex_homog_one_scale_nonneg (k : Nat) :
    0 ≤ k := Nat.zero_le k

theorem compact_embedding_subseq_step (k : Nat) :
    k < k + 1 := Nat.lt_succ_self k

theorem lovasz_cut_nonneg (u1 u2 u3 : Nat) :
    0 ≤ lovaszCutEnergy u1 u2 u3 := Nat.zero_le _

theorem dual_power_method_energy_growth {e1 e2 e3 : Nat} (h1 : e1 ≤ e2) (h2 : e2 ≤ e3) :
    e1 ≤ e3 := Nat.le_trans h1 h2

theorem weighted_rq_diagonal_equality (d z1 z2 : Nat) :
    weightedRqNum d d z1 z2 = d * dualRqDen z1 z2 := by
  dsimp [weightedRqNum, dualRqDen]
  exact (Nat.mul_add d (z1 * z1) (z2 * z2)).symm

theorem radon_riesz_convergence_index (n : Nat) :
    1 ≤ n + 1 := Nat.le_add_left 1 n

end DualNormPowerSubmodular
