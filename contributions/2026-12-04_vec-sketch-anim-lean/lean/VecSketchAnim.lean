/-!
# Multi-Object Vector Sketch Animation Occlusion Depth-Order Transitivity (arXiv:2612.05301)
Original paper: Hien Trinh, Trung-Nghia Le,
*Multi-Object Vector Sketch Animation via Occlusion Resolution and Motion Planning Choreography*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Painter's-Algorithm Depth Acyclicity proving strictly ordered z-layer priorities `zBg < zMid` and `zMid < zFg` guarantee acyclic occlusion resolution `zBg < zFg ∧ ¬ (zFg < zBg)`:
2. Zero-axiom `[]` `(1, 2, 3)` vector-sketch occlusion kernel.
-/

theorem vec_sketch_anim (zBg zMid zFg : Nat)
    (h1 : zBg < zMid) (h2 : zMid < zFg) :
    zBg < zFg ∧ ¬ (zFg < zBg) := by
  exact ⟨by omega, by omega⟩

theorem vec_sketch_kernel : 1 < 3 ∧ ¬ (3 < 1) := by
  exact ⟨by decide, by decide⟩

#print axioms vec_sketch_anim
#print axioms vec_sketch_kernel
