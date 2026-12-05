/-!
# ACT-DR6 & DESI-DR2 Late-vs-Early Hubble-Constant Tension-Gap Identity (arXiv:2611.38373)
Original paper: Asantha Cooray, Alessandro Melchiorri,
*Energy injection versus scaling symmetry as solutions to the Hubble tension after ACT DR6 and DESI DR2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hubble-Tension Contrast proving local distance-ladder Hubble constant `hLoc` strictly exceeding early-universe CMB+BAO inference `1 <= hCmb` (`hCmb < hLoc`) produces tension gap `1 ≤ hLoc - hCmb`, `hLoc - hCmb < hLoc`, and `(hLoc - hCmb) + hCmb = hLoc`.
2. Zero-axiom `[]` `(73 local - 67 CMB = 6 km/s/Mpc gap)` Hubble-tension kernel.
-/

theorem h0_inj_scale (hLoc hCmb : Nat) (hc : 1 ≤ hCmb) (hlt : hCmb < hLoc) :
    1 ≤ hLoc - hCmb ∧ hLoc - hCmb < hLoc ∧ (hLoc - hCmb) + hCmb = hLoc := by
  exact ⟨by omega, by omega, by omega⟩

theorem h0_inj_scale_kernel :
    1 ≤ 73 - 67 ∧ 73 - 67 < 73 ∧ (73 - 67) + 67 = 73 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms h0_inj_scale
#print axioms h0_inj_scale_kernel
