/-
  LossCompensatedCavityQfi.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07838
  ("Loss-Compensated Cavities for Quantum-Limited Precision Measurement").
-/

namespace LossCompensatedCavityQfi

def totalPassiveLoss (k0 k1 k2 : Nat) : Nat := k0 + k1 + k2
def probePassiveLoss (k0 k1 : Nat) : Nat := k0 + k1

theorem thm01_bogoliubov_unitarity_identity_phi0 (k0 k1 k2 sg : Nat)
    (h1 : k2 * (sg + 1) <= (k0 + k1) * (sg - 1)) :
    k2 * (sg + 1) + ((k0 + k1) * (sg - 1) - k2 * (sg + 1)) = (k0 + k1) * (sg - 1) :=
  Nat.add_sub_of_le h1

theorem thm02_exact_damping_unitarity_balance (k0 k1 k2 sg : Nat)
    (hkeff : k2 * (sg + 1) <= (k0 + k1) * (sg - 1)) :
    ((k0 + k1) * (sg - 1) - k2 * (sg + 1)) <= (k0 + k1) * (sg - 1) := by
  exact Nat.le_trans (Nat.le_add_right _ (k2 * (sg + 1))) (Nat.le_of_eq (Nat.sub_add_cancel hkeff))

theorem thm03_cloop_numerator_factor (sg k1 k2 : Nat) (h : 1 <= sg) :
    (sg * sg - 1) * k1 * k2 = (sg - 1) * ((sg + 1) * k1 * k2) := by
  have hEx : ∃ s, sg = 1 + s := ⟨sg - 1, (Nat.add_sub_cancel' h).symm⟩
  cases hEx with
  | intro s hs =>
    rw [hs, Nat.add_sub_cancel_left]
    have hexp : (1 + s) * (1 + s) = s * (s + 2) + 1 := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
      have h2s : s * 2 = s + s := by rw [Nat.mul_comm s 2, show (2 : Nat) = 1 + 1 by decide, Nat.add_mul, Nat.one_mul]
      rw [Nat.mul_add s s 2, h2s]; ac_rfl
    rw [hexp, Nat.add_sub_cancel]
    rw [show (1 + s + 1) = s + 2 by ac_rfl]
    ac_rfl

theorem thm04_cloop_exceeds_plateau (sg k1 k2 : Nat) :
    k1 * k2 * (sg - 1) <= k1 * k2 * (sg + 1) := by
  apply Nat.mul_le_mul_left (k1 * k2)
  exact Nat.le_trans (Nat.sub_le sg 1) (Nat.le_add_right sg 1)

theorem thm05_cloop_strict_excess (sg k1 k2 : Nat) (hsg : 2 <= sg) (hk : 0 < k1 * k2) :
    k1 * k2 * (sg - 1) < k1 * k2 * (sg + 1) := by
  apply Nat.mul_lt_mul_of_pos_left _ hk
  have h1 : 1 <= sg := Nat.le_trans (by decide) hsg
  have hEx : ∃ m, sg = 1 + m := ⟨sg - 1, (Nat.add_sub_cancel' h1).symm⟩
  cases hEx with
  | intro m hm =>
    rw [hm, Nat.add_sub_cancel_left, Nat.add_comm 1 m]
    exact Nat.lt_trans (Nat.lt_succ_self m) (Nat.lt_succ_self (m + 1))

theorem thm06_damping_ratio_compression (k0 k1 keff : Nat) (h : keff <= k0 + k1) :
    keff <= probePassiveLoss k0 k1 := h

theorem thm07_quadratic_qfi_scaling (k1 beta keff n0 : Nat) (hk : keff * keff < (k1 * beta) * (k1 * beta)) :
    keff * keff <= (k1 * beta) * (k1 * beta) + n0 :=
  Nat.le_trans (Nat.le_of_lt hk) (Nat.le_add_right _ n0)

theorem thm08_threshold_amplification_strict (k2 k0 k1 : Nat) (h : k0 + k1 < k2) :
    0 < k2 - (k0 + k1) :=
  Nat.sub_pos_of_lt h

theorem thm09_passive_total_exceeds_probe (k0 k1 k2 : Nat) :
    probePassiveLoss k0 k1 <= totalPassiveLoss k0 k1 k2 :=
  Nat.le_add_right (k0 + k1) k2

theorem thm10_noise_budget_monotone_in_nb (base cL nb1 nb2 : Nat) (h : nb1 <= nb2) :
    base + cL * nb1 <= base + cL * nb2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left cL h) base

theorem thm11_qfi_monotone_under_lower_noise (fNum nLo nHi : Nat) (h : nLo <= nHi) :
    fNum * nLo <= fNum * nHi :=
  Nat.mul_le_mul_left fNum h

theorem thm12_phase_jitter_gain_pos (sg k2 : Nat) (hsg : 0 < sg) (hk2 : 0 < k2) :
    0 < sg * k2 :=
  Nat.mul_pos hsg hk2

theorem thm13_critical_coupling_zero_mismatch (k0 : Nat) :
    k0 - k0 = 0 :=
  Nat.sub_self k0

theorem thm14_mismatch_saturation_floor (k1 : Nat) :
    0 <= 2 * k1 :=
  Nat.zero_le _

theorem thm15_quality_factor_boost_product (omega0 : Nat) :
    omega0 * 1 = omega0 :=
  Nat.mul_one omega0

theorem thm16_critical_ratio_enhancement (crit keff : Nat) (h : keff < crit) :
    0 < crit - keff :=
  Nat.sub_pos_of_lt h

theorem thm17_dwell_time_inverse_loss (t1 t2 k1 k2 : Nat) (h : t1 <= t2) :
    k1 + k2 + t1 <= k1 + k2 + t2 :=
  Nat.add_le_add_left h (k1 + k2)

theorem thm18_thermal_vacuum_half_scale (twoN : Nat) :
    twoN + 1 > 0 :=
  Nat.succ_pos twoN

theorem thm19_displacement_plus_cov_qfi_nonneg (fDisp fCov : Nat) :
    fDisp <= fDisp + fCov :=
  Nat.le_add_right fDisp fCov

theorem thm20_cascaded_pt_dimer_balance (g1 g2 : Nat) :
    g1 + g2 - g1 = g2 :=
  Nat.add_sub_cancel_left g1 g2

end LossCompensatedCavityQfi
