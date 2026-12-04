/-!
# KeyLoc Sparse-Keypoint vs Dense-Gaussian Relocalization Memory Savings (arXiv:2612.05821)
Original paper: Wenlei Yang, Alessio Mazzucchelli, Elisa Ricci, Gabriele Costante, Yiming Wang, Simone Felicioni,
*KeyLoc: Keypoints, Not Gaussians, as Landmarks for Visual Relocalization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sparse-Landmark Map Compression proving storing `nKey < nGs` keypoint landmarks at `b >= 1` bytes each strictly shrinks relocalization map size `nKey * b < nGs * b`:
2. Zero-axiom `[]` `(5000 * 64 < 200000 * 64)` KeyLoc kernel.
-/

theorem keyloc_reloc (nKey nGs b : Nat) (hN : nKey < nGs) (hB : 1 ≤ b) :
    nKey * b < nGs * b := by
  exact Nat.mul_lt_mul_of_pos_right hN (by omega)

theorem keyloc_reloc_kernel : 5000 * 64 < 200000 * 64 := by
  decide

#print axioms keyloc_reloc
#print axioms keyloc_reloc_kernel
