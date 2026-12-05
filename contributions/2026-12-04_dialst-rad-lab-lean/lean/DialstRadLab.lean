/-!
# DIAL-ST Space-Radiation Accelerator Beam-Time Allocation Conservation (arXiv:2611.38836)
Original paper: Dilara Akturk, Arda Goroglu, Saleh Sultansoy et al.,
*DIAL-ST proposal: Dedicated International Accelerator Laboratory for Space Travel-related radiation research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Space-Radiation Beam Schedule proving partitioning `tot` accelerator hours into solar-particle-event tests `spe` and galactic-cosmic-ray heavy-ion runs `1 <= gcr` (`spe + gcr = tot`) yields `spe < tot` and `tot - spe = gcr`.
2. Zero-axiom `[]` `(350 SPE + 650 GCR = 1000 beam hours)` DIAL-ST kernel.
-/

theorem dialst_rad_lab (spe gcr tot : Nat) (hg : 1 ≤ gcr) (hSum : spe + gcr = tot) :
    spe < tot ∧ tot - spe = gcr := by
  exact ⟨by omega, by omega⟩

theorem dialst_rad_lab_kernel :
    350 < 1000 ∧ 1000 - 350 = 650 := by
  exact ⟨by decide, rfl⟩

#print axioms dialst_rad_lab
#print axioms dialst_rad_lab_kernel
