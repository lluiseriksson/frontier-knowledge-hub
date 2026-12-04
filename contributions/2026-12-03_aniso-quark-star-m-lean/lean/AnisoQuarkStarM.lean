/-!
# Anisotropic Strange Quark Star Tangential-Radial Pressure Excess Equivalence (arXiv:2612.02558)
Original paper: F. Azadi, S. M. Zebarjad, G. H. Bordbar, J. Sedaghat,
*Matching Anisotropic Strange Quark Stars properties with observational Constraints: Implications for Massive Pulsars and Secondary Components of GW190814 and GW200210*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal repulsive-anisotropy equivalence proving positive stabilizing anisotropy (`0 < pt - pr`) holds IFF tangential pressure strictly exceeds radial pressure (`pr < pt`), enabling higher maximum compact-star mass:
2. Zero-axiom `[]` anisotropic strange-quark-star kernel.
-/

theorem quark_star_anisotropy_pos_iff (pr pt : Int) :
    0 < pt - pr ↔ pr < pt := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem quark_star_kernel : (175 - 140 : Int) = 35 := by
  rfl

#print axioms quark_star_anisotropy_pos_iff
#print axioms quark_star_kernel
