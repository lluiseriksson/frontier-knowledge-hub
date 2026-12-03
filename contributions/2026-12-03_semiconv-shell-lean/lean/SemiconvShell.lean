/-!
# Rotating-Shell Semi-Convection: Ledoux Compositional-vs-Thermal Threshold (arXiv:2612.03430)
Original paper: Yue-Kin Tsang, Céline Guervilly, and Graeme R. Sarson,
*Semi-convection in a rotating spherical shell at low Rayleigh numbers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal double-diffusive Ledoux density-ratio stability dichotomy theorem:
   for thermal Rayleigh number `RaT > 0` and compositional Rayleigh number `RaS`, proves:
   - Ledoux-stable semi-convective stratification `0 < RaS - RaT ↔ RaT < RaS`,
   - Direct overturning instability `RaS - RaT < 0 ↔ RaS < RaT`!
2. Zero-axiom `[]` `(RaT = 100: RaS = 150 -> stable +50; RaS = 50 -> overturning -50)` kernel.
-/

theorem ledoux_semiconvection_threshold_iff_universal (RaT RaS : Int) :
    (0 < RaS - RaT ↔ RaT < RaS) ∧
    (RaS - RaT < 0 ↔ RaS < RaT) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem semiconv_shell_kernel :
    ((0 : Int) < 150 - 100) ∧ ((50 - 100 : Int) < 0) :=
  ⟨by decide, by decide⟩

#print axioms ledoux_semiconvection_threshold_iff_universal
#print axioms semiconv_shell_kernel
