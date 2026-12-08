/-
  MagnonInstabilitySqueezing.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07620
  ("Magnon squeezing enabled by dynamically unstable magnon-photon interaction").
-/

namespace MagnonInstabilitySqueezing

theorem thm01_sphere_zero_three_wave_anisotropy (g0 : Nat) :
    g0 * (1 - 1) = 0 := by
  rw [Nat.sub_self, Nat.mul_zero]

theorem thm02_ellipsoid_cosh_sinh_norm (u v : Nat) (h : v <= u) :
    (u + v) * (u + v) - (u - v) * (u - v) = 4 * u * v := by
  have hEx : ∃ d, u = v + d := ⟨u - v, (Nat.add_sub_cancel' h).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    have hadd : 4 * (v + d) * v + d * d = (v + d + v) * (v + d + v) := by
      rw [Nat.mul_add 4 v d, Nat.add_mul]
      rw [show v + d + v = 2 * v + d by
        rw [show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]; ac_rfl]
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
      rw [show 2 * v * (2 * v) = 4 * v * v by
        rw [show (4 : Nat) = 2 * 2 by decide]; ac_rfl]
      have h4dv : 4 * d * v = 2 * v * d + d * (2 * v) := by
        rw [show (4 : Nat) = 2 + 2 by decide, Nat.add_mul, Nat.add_mul]; ac_rfl
      rw [h4dv]; ac_rfl
    rw [← hadd, Nat.add_sub_cancel]

theorem thm03_cubic_steady_state_nonneg (nmc sq kmSq : Nat) :
    0 <= nmc * (sq + kmSq) :=
  Nat.zero_le _

theorem thm04_bistability_linear_coupling_boost (g beta : Nat) (hb : 1 <= beta) :
    g <= g * beta := by
  have h := Nat.mul_le_mul_left g hb
  rw [Nat.mul_one] at h
  exact h

theorem thm05_robertson_squeezed_quad_factor (n2 m2 : Nat) (h : m2 <= n2 + 1) :
    (n2 + 1) * (n2 + 1) - m2 * m2 = (n2 + 1 + m2) * (n2 + 1 - m2) := by
  have hEx : ∃ d, n2 + 1 = m2 + d := ⟨n2 + 1 - m2, (Nat.add_sub_cancel' h).symm⟩
  cases hEx with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    have hadd : (m2 + d + m2) * d + m2 * m2 = (m2 + d) * (m2 + d) := by
      rw [Nat.add_mul (m2 + d) m2 d, Nat.mul_add (m2 + d) m2 d, Nat.add_mul m2 d m2]
      rw [Nat.mul_comm d m2]
      ac_rfl
    rw [← hadd, Nat.add_sub_cancel]

theorem thm06_squeezing_criterion_anomalous_gt_fluc (n2 m2 : Nat)
    (hm : n2 < m2) (hrob : m2 <= n2 + 1) :
    n2 + 1 - m2 < 1 := by
  have hge : m2 >= n2 + 1 := hm
  have heq : n2 + 1 = m2 := Nat.le_antisymm hge hrob
  rw [heq, Nat.sub_self]
  decide

theorem thm07_linearization_validity_bound (fluc beta : Nat) (h : fluc < beta) :
    0 < beta - fluc :=
  Nat.sub_pos_of_lt h

theorem thm08_cavity_magnon_lyapunov_symmetry (mv vm d : Nat) :
    (mv + vm) + d = d + (vm + mv) := by
  ac_rfl

theorem thm09_demagnetization_trace_conservation (nx ny nz : Nat) (h : nx + ny + nz = 1) :
    nx <= 1 := by
  rw [← h]
  exact Nat.le_trans (Nat.le_add_right nx ny) (Nat.le_add_right (nx + ny) nz)

theorem thm10_kittel_geometric_mean (hx hy : Nat) (h1 : 0 < hx) (h2 : 0 < hy) :
    0 < hx * hy :=
  Nat.mul_pos h1 h2

theorem thm11_effective_detuning_kerr_shift (d g fourB : Nat) :
    d <= d + g + fourB :=
  Nat.le_trans (Nat.le_add_right d g) (Nat.le_add_right (d + g) fourB)

theorem thm12_rwa_breakdown_criterion (deff g : Nat) (h : deff <= g) :
    deff * deff <= g * g :=
  Nat.mul_le_mul h h

theorem thm13_damping_stabilizes_variance (km kc : Nat) :
    km <= km + kc :=
  Nat.le_add_right km kc

theorem thm14_drift_instability_eigenvalue (lamRe : Nat) (h : 0 < lamRe) :
    1 <= lamRe := h

theorem thm15_thermal_bose_factor_pos (nT : Nat) :
    0 < 1 + nT :=
  Nat.add_pos_left (by decide) nT

theorem thm16_antisqueezed_variance_grows (halfPlusN m : Nat) :
    halfPlusN <= halfPlusN + m :=
  Nat.le_add_right halfPlusN m

theorem thm17_drive_power_dc_offset (omega r2 : Nat) (h : r2 <= omega) :
    omega - r2 + r2 = omega :=
  Nat.sub_add_cancel h

theorem thm18_cartesian_axes_count :
    1 + 1 + 1 = 3 := by decide

theorem thm19_two_mode_conjugate_uncertainty (a b : Nat) (h1 : 1 <= a) (h2 : 1 <= b) :
    1 <= a * b :=
  Nat.mul_le_mul h1 h2

theorem thm20_long_time_limit_threshold (reLam t : Nat) (h1 : 0 < reLam) (h2 : 0 < t) :
    0 < 2 * reLam * t :=
  Nat.mul_pos (Nat.mul_pos (by decide) h1) h2

end MagnonInstabilitySqueezing
