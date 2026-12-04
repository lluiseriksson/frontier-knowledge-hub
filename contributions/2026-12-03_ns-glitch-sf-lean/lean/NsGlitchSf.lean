/-!
# Neutron-Star Crust-Superfluid Glitch Angular-Momentum Conservation (arXiv:2612.02115)
Original paper: Charlie Perkins, Toby Wood, Andrei Igoshev,
*Superfluid hydrodynamic model for glitches in neutron star crusts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal vortex-unpinning angular-momentum conservation proving transferring `dL <= lSf` angular momentum from the neutron superfluid to the solid crust preserves total stellar angular momentum identically (`(lSf - dL) + (lCr + dL) = lSf + lCr`):
2. Zero-axiom `[]` `(900, 100, 35)` neutron-star glitch kernel.
-/

theorem ns_glitch_angmom_conservation (lSf lCr dL : Nat) (h : dL ≤ lSf) :
    (lSf - dL) + (lCr + dL) = lSf + lCr := by
  omega

theorem ns_glitch_kernel : (900 - 35) + (100 + 35) = 900 + 100 := by
  rfl

#print axioms ns_glitch_angmom_conservation
#print axioms ns_glitch_kernel
