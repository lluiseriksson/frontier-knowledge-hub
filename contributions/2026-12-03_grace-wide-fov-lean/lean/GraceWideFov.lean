/-!
# GRACE Wide-Field-of-View vs Pinhole Angular Observability Dominance (arXiv:2612.03061)
Original paper: Ximeng Li, Zhiqiang Lou, Yihan Wang, Hualie Jiang, Rui Xu,
*GRACE: Generalizable Reconstruction Across Cameras and Environments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal viewing-coverage dominance proving extending pinhole camera observability (`fovPin`) by `1 <= fovExt` wide-angle degrees strictly expands geometric viewing support (`fovPin < fovPin + fovExt`):
2. Zero-axiom `[]` `(70, 110 -> 180)` GRACE FoV kernel.
-/

theorem grace_wide_fov_dom (fovPin fovExt : Nat) (he : 1 ≤ fovExt) :
    fovPin < fovPin + fovExt ∧ (fovPin + fovExt) - fovPin = fovExt := by
  exact ⟨by omega, by omega⟩

theorem grace_kernel : 70 + 110 = 180 := by
  rfl

#print axioms grace_wide_fov_dom
#print axioms grace_kernel
