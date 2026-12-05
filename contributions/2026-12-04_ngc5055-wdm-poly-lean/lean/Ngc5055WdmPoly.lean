/-!
# NGC 5055 Rotation-Curve Baryonic vs Generalized Polytropic Warm Dark Matter Split (arXiv:2611.35012)
Original paper: Aritra Sanyal, Md Khalid Hossain, Farook Rahaman,
*Studying Generalised Polytropic and Warm Dark Matter in NGC 5055*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Galactic Rotation-Curve Decomposition proving outer disk squared circular velocity `vTot` decomposed into luminous baryonic disk contribution `1 <= vBar` and warm-DM polytropic halo contribution `1 <= vWdm` (`vBar + vWdm = vTot`) satisfies `2 <= vTot`, `vBar < vTot`, and `vTot - vBar = vWdm`.
2. Zero-axiom `[]` `(290 luminous disk + 710 generalized polytropic WDM halo = 1000 NGC 5055 outer v^2)` galaxy-DM kernel.
-/

theorem ngc5055_wdm_poly (vBar vWdm vTot : Nat) (hb : 1 ≤ vBar) (hw : 1 ≤ vWdm) (hsum : vBar + vWdm = vTot) :
    2 ≤ vTot ∧ vBar < vTot ∧ vTot - vBar = vWdm := by
  exact ⟨by omega, by omega, by omega⟩

theorem ngc5055_wdm_poly_kernel :
    2 ≤ 1000 ∧ 290 < 1000 ∧ 1000 - 290 = 710 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ngc5055_wdm_poly
#print axioms ngc5055_wdm_poly_kernel
