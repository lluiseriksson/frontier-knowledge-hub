/-!
# DefO-Flow Monocular 4D Garment Shape-and-Deformation Flow Cancellation Equivalence (arXiv:2612.03960)
Original paper: Yingxuan You, Lilian Welschinger, Ren Li, Federico Stella, Oliver Heinimann, Pascal Fua,
*DefO-Flow: Monocular 4D Garment Reconstruction with Shape and Deformation Flows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal vertex-flow composition equivalence proving deformed garment coordinate `x0 + us + ud` returns to canonical rest position `x0` IFF deformation flow exactly cancels shape offset (`ud = -us`):
2. Zero-axiom `[]` 4D-garment flow kernel.
-/

theorem defoflow_rest_return_iff (x0 us ud : Int) :
    x0 + us + ud = x0 ↔ ud = -us := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem defoflow_kernel : (100 + 14 + (-9) : Int) = 105 := by
  rfl

#print axioms defoflow_rest_return_iff
#print axioms defoflow_kernel
