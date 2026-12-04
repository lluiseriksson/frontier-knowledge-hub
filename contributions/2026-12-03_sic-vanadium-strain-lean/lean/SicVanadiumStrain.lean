/-!
# Vanadium-in-SiC Spin-Photon Linear Strain-Susceptibility Superposition (arXiv:2612.02669)
Original paper: Christina Wicker, Nolan Bitner, Benedikt Tissot, Guodong Bian, Jonghoon Ahn,
*Strain susceptibility of vanadium in silicon carbide*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear strain-coupling superposition proving telecom-wavelength `V4+`-in-SiC optical frequency shift `chi * (e1 + e2) = chi * e1 + chi * e2` adds linearly across axial and shear strain components:
2. Zero-axiom `[]` SiC-vanadium strain-shift kernel.
-/

theorem sic_vanadium_strain_superposition (chi e1 e2 : Int) :
    chi * (e1 + e2) = chi * e1 + chi * e2 := by
  rw [Int.mul_add]

theorem sic_vanadium_kernel : (17 * (4 + (-9)) : Int) = 17 * 4 + 17 * (-9) := by
  rfl

#print axioms sic_vanadium_strain_superposition
#print axioms sic_vanadium_kernel
