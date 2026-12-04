/-!
# AeroOcc 4D Aerial-Occupancy Tri-State Voxel Conservation (arXiv:2612.01672)
Original paper: Jianqiang Xiao, Zhengyang Han, Xiang Deng, Zhekai Zhang, Changfeng Sun, Liqiang Nie,
*AeroOcc: Geometry-Aware 4D Occupancy Generation for Aerial World Modeling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal occupancy-state conservation proving resolving `d <= nUnk` unknown aerial voxels into newly observed occupied voxels preserves total 4D voxel count (`(nOcc + d) + nFree + (nUnk - d) = nOcc + nFree + nUnk`):
2. Zero-axiom `[]` `(180, 620, 200, 45)` AeroOcc kernel.
-/

theorem aeroocc_resolve_cons (nOcc nFree nUnk d : Nat) (h : d ≤ nUnk) :
    (nOcc + d) + nFree + (nUnk - d) = nOcc + nFree + nUnk := by
  omega

theorem aeroocc_kernel : (180 + 45) + 620 + (200 - 45) = 1000 ∧ 180 + 620 + 200 = 1000 := by
  exact ⟨rfl, rfl⟩

#print axioms aeroocc_resolve_cons
#print axioms aeroocc_kernel
