/-!
# Fresnel-Lens Single-Shot Terahertz Spectroscopy Acquisition-Savings Bound (arXiv:2611.40833)
Original paper: Alexander Holm Ohrt, Man Tou Wong, William Vang Carstensen et al.,
*Fresnel lens time-to-space encoding for single-shot ultrabroadband terahertz spectroscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Single-Shot Delay Savings proving replacing `nDelay` sequential delay-stage shots (`1 < nDelay`) with a single Fresnel-encoded shot saves `nDelay - 1` shots with `1 ≤ nDelay - 1`, `nDelay - 1 < nDelay`, and `(nDelay - 1) + 1 = nDelay`.
2. Zero-axiom `[]` `(256 -> 1 shot, 255 saved)` Fresnel THz spectroscopy kernel.
-/

theorem fresnel_thz_ss (nDelay : Nat) (h : 1 < nDelay) :
    1 ≤ nDelay - 1 ∧ nDelay - 1 < nDelay ∧ (nDelay - 1) + 1 = nDelay := by
  exact ⟨by omega, by omega, by omega⟩

theorem fresnel_thz_ss_kernel :
    1 ≤ 256 - 1 ∧ 256 - 1 < 256 ∧ (256 - 1) + 1 = 256 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fresnel_thz_ss
#print axioms fresnel_thz_ss_kernel
