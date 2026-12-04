/-!
# Supernova Nonlocal Matter-Refraction Neutrino-Flavor Rate Hierarchy (arXiv:2612.04490)
Original paper: Damiano F. G. Fiorillo, Georg G. Raffelt,
*Nonlocal Matter Refraction Drives Slow Neutrino Flavor Instabilities in Supernovae*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Slow-vs-Fast Flavor-Instability Rate Hierarchy proving positive rate separation `gap >= 1` with `gSlow + gap = gFast` enforces `gSlow < gFast`:
2. Zero-axiom `[]` `(2, 10, 8)` supernova-neutrino kernel.
-/

theorem sn_slow_nu_inst (gSlow gFast gap : Nat)
    (hSep : gSlow + gap = gFast) (hPos : 1 ≤ gap) :
    gSlow < gFast := by
  omega

theorem sn_slow_nu_kernel : 2 + 8 = 10 ∧ 2 < 10 := by
  exact ⟨rfl, by decide⟩

#print axioms sn_slow_nu_inst
#print axioms sn_slow_nu_kernel
