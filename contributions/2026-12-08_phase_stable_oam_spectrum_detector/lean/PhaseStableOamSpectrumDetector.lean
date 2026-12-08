namespace PhaseStableOamSpectrumDetector

/-- Squared complex amplitude `re^2 + im^2`. -/
def modeProbSq (re im : Int) : Int := re * re + im * im

/-- Interferometric phase difference `phiCw - phiCcw`. -/
def sagnacPhaseDiff (phiCw phiCcw : Int) : Int := phiCw - phiCcw

/-- Azimuthal orbital angular momentum conservation residual `(ls + li) - lp`. -/
def oamResidual (ls li lp : Int) : Int := ls + li - lp

theorem modeProbSq_nonneg (re im : Int) : 0 <= modeProbSq re im := by
  dsimp [modeProbSq]
  have s1 : 0 <= re * re := by
    cases Int.le_total 0 re with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -re := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  have s2 : 0 <= im * im := by
    cases Int.le_total 0 im with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -im := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg s1 s2

theorem modeProbSq_conj_invariant (re im : Int) :
    modeProbSq re (-im) = modeProbSq re im := by
  dsimp [modeProbSq]
  rw [Int.neg_mul_neg im im]

theorem modeProbSq_phase_flip (re im : Int) :
    modeProbSq (-re) (-im) = modeProbSq re im := by
  dsimp [modeProbSq]
  rw [Int.neg_mul_neg re re, Int.neg_mul_neg im im]

theorem modeProbSq_zero_imag (re : Int) : modeProbSq re 0 = re * re := by
  dsimp [modeProbSq]
  rw [Int.add_zero]

theorem sagnacPhaseDiff_common_drift (phiCw phiCcw drift : Int) :
    sagnacPhaseDiff (phiCw + drift) (phiCcw + drift) = sagnacPhaseDiff phiCw phiCcw := by
  dsimp [sagnacPhaseDiff]
  rw [Int.sub_eq_add_neg (a := phiCw + drift) (b := phiCcw + drift), Int.neg_add (a := phiCcw) (b := drift)]
  rw [Int.add_assoc phiCw drift (-phiCcw + -drift), Int.add_comm (-phiCcw) (-drift)]
  rw [← Int.add_assoc drift (-drift) (-phiCcw), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := phiCw) (b := phiCcw)]

theorem sagnacPhaseDiff_balanced_zero (phi : Int) : sagnacPhaseDiff phi phi = 0 := by
  dsimp [sagnacPhaseDiff]
  exact Int.sub_self phi

theorem sagnacPhaseDiff_antisymm (a b : Int) :
    sagnacPhaseDiff a b = -(sagnacPhaseDiff b a) := by
  dsimp [sagnacPhaseDiff]
  rw [Int.neg_sub]

theorem oamResidual_conserved {ls li lp : Int} (h : ls + li = lp) :
    oamResidual ls li lp = 0 := by
  dsimp [oamResidual]
  rw [h, Int.sub_self]

theorem oamResidual_exchange_symm (ls li lp : Int) :
    oamResidual ls li lp = oamResidual li ls lp := by
  dsimp [oamResidual]
  rw [Int.add_comm ls li]

theorem oamResidual_conjugate_cancel (l : Int) : oamResidual l (-l) 0 = 0 := by
  dsimp [oamResidual]
  rw [Int.add_right_neg, Int.sub_zero]

theorem radial_sum_lower_bound {p0 p1 : Int} (_h0 : 0 <= p0) (h1 : 0 <= p1) :
    p0 <= p0 + p1 := by
  have ha := Int.add_le_add_left h1 p0
  rw [Int.add_zero] at ha
  exact ha

theorem oam_visibility_upper_bound {iMax iMin : Int} (h : 0 <= iMin) :
    iMax - iMin <= iMax := by
  have h1 := Int.sub_le_sub_left h iMax
  rw [Int.sub_zero] at h1
  exact h1

theorem oam_contrast_nonneg {iMax iMin : Int} (h : iMin <= iMax) :
    0 <= iMax - iMin := Int.sub_nonneg.mpr h

theorem two_photon_oam_sum_scale (k ls li : Int) :
    k * ls + k * li = k * (ls + li) := (Int.mul_add k ls li).symm

theorem lg_radial_order_count (pMax : Nat) : 0 < pMax + 1 :=
  Nat.succ_pos pMax

theorem interferometer_path_balance (l1 l2 : Int) (h : l1 = l2) : l1 - l2 = 0 := by
  rw [h, Int.sub_self]

theorem biphoton_pump_oam_double (lp : Int) : lp + lp = 2 * lp := (Int.two_mul lp).symm

theorem coincidence_prob_sum_le_unit {subP totP : Int} (h : subP <= totP) :
    0 <= totP - subP := Int.sub_nonneg.mpr h

theorem detector_channel_grid_pos {nL nP : Nat} (hl : 1 <= nL) (hp : 1 <= nP) :
    1 <= nL * nP := Nat.mul_le_mul hl hp

theorem oam_mirror_reflection_neg (l : Int) : -(-l) = l := Int.neg_neg l

end PhaseStableOamSpectrumDetector
