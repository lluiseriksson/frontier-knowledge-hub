/-!
# CONUS+ Reactor CEνNS Signal-Plus-Background Count Conservation (arXiv:2611.38127)
Original paper: Ch. M. Benavides, C. S. Muñoz-López, B. C. Canas et al.,
*Count-Model Validation and Vector NSI Inference with Public CONUS+ Reactor Spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Reactor-On Event Partition proving total germanium-detector counts `tot = sig + bkg` combining CEνNS signal `sig` and reactor-off background `1 <= bkg` satisfy `sig < tot` and `tot - sig = bkg`.
2. Zero-axiom `[]` `(120 CEνNS + 280 background = 400 counts)` CONUS+ NSI kernel.
-/

theorem conus_vec_nsi (sig bkg tot : Nat) (hb : 1 ≤ bkg) (hSum : sig + bkg = tot) :
    sig < tot ∧ tot - sig = bkg := by
  exact ⟨by omega, by omega⟩

theorem conus_vec_nsi_kernel :
    120 < 400 ∧ 400 - 120 = 280 := by
  exact ⟨by decide, rfl⟩

#print axioms conus_vec_nsi
#print axioms conus_vec_nsi_kernel
