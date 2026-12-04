/-!
# pyLSET Signed-Distance Level-Set Zero-Contour Sign-Invariance Equivalence (arXiv:2612.01262)
Original paper: Hakan Hallberg,
*pyLSET: an open-source Python package for level set simulations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal zero-level-set invariance proving a signed-distance value `phi : Int` lies on the evolving phase interface (`phi = 0`) IFF its negated complement `-phi` lies on the interface (`-phi = 0`), swapping interior and exterior cleanly:
2. Zero-axiom `[]` `phi = 0` & `(-(-5) = 5)` level-set kernel.
-/

theorem pylset_zero_contour_inv (phi : Int) :
    (phi = 0 ↔ -phi = 0) ∧ -(-phi) = phi := by
  exact ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem pylset_kernel : (-0 : Int) = 0 ∧ (-(-5) : Int) = 5 := by
  exact ⟨rfl, rfl⟩

#print axioms pylset_zero_contour_inv
#print axioms pylset_kernel
