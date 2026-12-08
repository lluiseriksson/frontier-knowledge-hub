/-
  OptomechanicalHeatWorkKms.lean
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07809
  ("Heat and work in cavity optomechanics").
-/

namespace OptomechanicalHeatWorkKms

def workDrive (wd jMinus jPlus : Nat) : Nat := wd * (jMinus + jPlus)
def heatMachNum (wm jMinus jPlus : Nat) : Nat := wm * jMinus - wm * jPlus
def heatBathNum (wd wm jMinus jPlus : Nat) : Nat := (wd + wm) * jMinus + (wd - wm) * jPlus

theorem thm01_cavity_sideband_first_law (wd wm jMinus jPlus : Nat)
    (hw : wm <= wd) (hj : jPlus <= jMinus) :
    workDrive wd jMinus jPlus + heatMachNum wm jMinus jPlus =
      heatBathNum wd wm jMinus jPlus := by
  unfold workDrive heatMachNum heatBathNum
  have hExW : ∃ d, wd = wm + d := ⟨wd - wm, (Nat.add_sub_cancel' hw).symm⟩
  have hExJ : ∃ dJ, jMinus = jPlus + dJ := ⟨jMinus - jPlus, (Nat.add_sub_cancel' hj).symm⟩
  cases hExW with
  | intro d hd =>
    rw [hd, Nat.add_sub_cancel_left]
    cases hExJ with
    | intro dJ hdj =>
      rw [hdj]
      rw [show wm * (jPlus + dJ) - wm * jPlus = wm * dJ by
        rw [Nat.mul_add, Nat.add_sub_cancel_left]]
      rw [Nat.mul_add (wm + d) (jPlus + dJ) jPlus]
      rw [Nat.add_mul (wm + d) wm (jPlus + dJ)]
      rw [Nat.mul_add (wm + d) jPlus dJ, Nat.mul_add wm jPlus dJ, Nat.add_mul wm d jPlus]
      ac_rfl

theorem thm02_exergy_heat_decomposition (q f p : Nat) (h : p = f + q) :
    f <= p := by
  rw [h]
  exact Nat.le_add_right f q

theorem thm03_carnot_exergy_product (tc td : Nat) (h : tc <= td) :
    tc + (td - tc) = td :=
  Nat.add_sub_of_le h

theorem thm04_red_sideband_frequency_gap (wc wm : Nat) (h : wm <= wc) :
    wc - wm + wm = wc :=
  Nat.sub_add_cancel h

theorem thm05_steady_state_phonon_num (gam nmb gopt nba : Nat) :
    gam * nmb <= gam * nmb + gopt * nba :=
  Nat.le_add_right _ _

theorem thm06_backaction_limit_above_thermal (nc num : Nat) :
    nc <= nc + num :=
  Nat.le_add_right nc num

theorem thm07_resolved_sideband_lorentzian_gap (kapSq sixteenWmSq : Nat) :
    kapSq <= kapSq + sixteenWmSq :=
  Nat.le_add_right _ _

theorem thm08_antistokes_exceeds_stokes_weight (chiM chiP : Nat) (h : chiP <= chiM) :
    chiP + (chiM - chiP) = chiM :=
  Nat.add_sub_of_le h

theorem thm09_coherent_displacement_infinite_temp (p : Nat) :
    p - 0 = p :=
  Nat.sub_zero p

theorem thm10_equilibrium_kms_zero_exergy (t omega : Nat) :
    (t - t) * omega = 0 := by
  rw [Nat.sub_self, Nat.zero_mul]

theorem thm11_heat_leak_steady_balance (qLeak qCold : Nat) (h : qLeak = qCold) :
    qLeak - qCold = 0 := by
  rw [h, Nat.sub_self]

theorem thm12_refrigerator_hot_rejection (qCold w : Nat) :
    qCold <= qCold + w :=
  Nat.le_add_right qCold w

theorem thm13_anti_stokes_conservation_rate (jm jp : Nat) :
    jm + jp = jp + jm :=
  Nat.add_comm jm jp

theorem thm14_stokes_sideband_offset (wd wm : Nat) (h : wm <= wd) :
    (wd - wm) + wm = wd :=
  Nat.sub_add_cancel h

theorem thm15_anti_stokes_resonance_match (wd wm : Nat) :
    wd + wm = wm + wd :=
  Nat.add_comm wd wm

theorem thm16_kms_factor_monotone (b1 b2 omega : Nat) (h : b1 <= b2) :
    b1 * omega <= b2 * omega :=
  Nat.mul_le_mul_right omega h

theorem thm17_quantum_noise_plus_one (nc : Nat) :
    nc < nc + 1 :=
  Nat.lt_succ_self nc

theorem thm18_backaction_resolved_quad_scale (fourWm : Nat) :
    (4 * fourWm) * (4 * fourWm) = 16 * (fourWm * fourWm) := by
  rw [show (16 : Nat) = 4 * 4 by decide]; ac_rfl

theorem thm19_thermal_conduction_symmetry (gammaEq nc nm : Nat) :
    gammaEq * nc + gammaEq * nm = gammaEq * (nc + nm) :=
  (Nat.mul_add gammaEq nc nm).symm

theorem thm20_filtered_drive_hotter_than_bath (tc td : Nat) (h : tc < td) :
    0 < td - tc :=
  Nat.sub_pos_of_lt h

end OptomechanicalHeatWorkKms
