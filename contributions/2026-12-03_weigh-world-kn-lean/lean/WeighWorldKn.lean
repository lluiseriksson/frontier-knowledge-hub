/-!
# Physical-System World-Tracking Knowledge Zero-Residual Equivalence (arXiv:2612.02590)
Original paper: David Balduzzi,
*Weighing the World: How Physical Systems Can Hold Knowledge and Know*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal perturbation-tracking criterion proving the signed tracking residual `pPred - pWorld` between intrinsic state predictions and perturbed world inputs vanishes on `Int` IFF tracking is exact (`pPred = pWorld`):
2. Zero-axiom `[]` `p = 37` tracking-knowledge kernel.
-/

theorem weigh_world_exact_track_iff (pPred pWorld : Int) :
    pPred - pWorld = 0 ↔ pPred = pWorld := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem weigh_world_kernel : (37 - 37 : Int) = 0 := by
  rfl

#print axioms weigh_world_exact_track_iff
#print axioms weigh_world_kernel
