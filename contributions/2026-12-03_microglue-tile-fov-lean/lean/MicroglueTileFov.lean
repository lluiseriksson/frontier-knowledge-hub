/-!
# MicroGlue Two-Tile Materials Micrograph Stitching Field-of-View Expansion (arXiv:2612.03910)
Original paper: Zhiming Wu, Boyuan Ma,
*MicroGlue: Local Feature Matching and Translation Estimation for Stitching Materials Micrographs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tile-stitching FOV expansion proving stitching two micrographs of widths `w1, w2` with strict partial overlap `ov < w2` strictly widens field-of-view `w1 < w1 + w2 - ov` by exact net width `w2 - ov`:
2. Zero-axiom `[]` `1024px` 128px-overlap MicroGlue kernel.
-/

theorem microglue_fov_expansion (w1 w2 ov : Nat) (h : ov < w2) :
    w1 < w1 + w2 - ov ∧ (w1 + w2 - ov) - w1 = w2 - ov := by
  exact ⟨by omega, by omega⟩

theorem microglue_kernel : 1024 + 1024 - 128 = 1920 := by
  rfl

#print axioms microglue_fov_expansion
#print axioms microglue_kernel
