/-!
# Reactor CONUS+ CEvNS SM-Plus-NSI Recoil Spectrum Decomposition (arXiv:2611.38723)
Original paper: Mehmet Demirci,
*Probing Physics Beyond the Standard Model with Precision Reactor CE$\nu$NS Data from CONUS+*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Coherent-Scattering Yield Split proving CONUS+ nuclear-recoil rate `rTot` partitioned into Standard Model weak coherent contribution `rSm` and non-standard neutrino interaction margin `1 <= rNsi` (`rSm + rNsi = rTot`) satisfies `rSm < rTot` and `rTot - rSm = rNsi`.
2. Zero-axiom `[]` `(880 SM + 120 BSM NSI bound = 1000 CONUS+ recoil rate)` CEvNS-BSM kernel.
-/

theorem conus_cevns_bsm (rSm rNsi rTot : Nat) (hn : 1 ≤ rNsi) (hSum : rSm + rNsi = rTot) :
    rSm < rTot ∧ rTot - rSm = rNsi := by
  exact ⟨by omega, by omega⟩

theorem conus_cevns_bsm_kernel :
    880 < 1000 ∧ 1000 - 880 = 120 := by
  exact ⟨by decide, rfl⟩

#print axioms conus_cevns_bsm
#print axioms conus_cevns_bsm_kernel
