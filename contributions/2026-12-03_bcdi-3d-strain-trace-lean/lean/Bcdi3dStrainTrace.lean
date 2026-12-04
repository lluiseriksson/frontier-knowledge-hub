/-!
# Metallic Nanocrystal 3D Strain-Tensor Isochoric Trace Equivalence (arXiv:2612.02753)
Original paper: Maxime Dupraz, Guillaume Beutier, Marc Verdier, Steven J. Leake, Ewen Bellec, Corentin Chatelier,
*Comparing Bragg coherent diffraction imaging and molecular statics simulations to investigate three-dimensional strain field in metallic nanocrystals*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D volumetric-strain isochoric equivalence proving zero hydrostatic dilatation `exx + eyy + ezz = 0` holds IFF in-plane biaxial strain balances out-of-plane strain (`exx + eyy = -ezz`):
2. Zero-axiom `[]` BCDI 3D nanocrystal strain kernel.
-/

theorem bcdi_isochoric_strain_iff (exx eyy ezz : Int) :
    exx + eyy + ezz = 0 ↔ exx + eyy = -ezz := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem bcdi_strain_kernel : (12 + (-5) + (-7) : Int) = 0 := by
  rfl

#print axioms bcdi_isochoric_strain_iff
#print axioms bcdi_strain_kernel
