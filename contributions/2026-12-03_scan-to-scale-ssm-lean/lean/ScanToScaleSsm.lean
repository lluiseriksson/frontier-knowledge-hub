/-!
# Scan-to-Scale Vision Multi-Scale 2x2 Spatial Pyramid Reduction Identity (arXiv:2612.03931)
Original paper: Yejun Jung, Dongyun Kim, Sungjoon Choi,
*From Scan to Scale: Rethinking State-Space Models for Vision*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D multi-scale reduction identity proving coarsening a `(2 * h) x (2 * w)` token grid by 2x along both spatial axes removes exact `3 * (h * w)` spatial tokens (`(2 * h) * (2 * w) - h * w = 3 * (h * w)`):
2. Zero-axiom `[]` `56x56 -> 28x28` vision-pyramid kernel.
-/

theorem scan_to_scale_pyramid_drop (h w : Nat) :
    (2 * h) * (2 * w) - h * w = 3 * (h * w) := by
  have h4 : (2 * h) * (2 * w) = 4 * (h * w) := by
    rw [Nat.mul_assoc, ← Nat.mul_assoc h 2 w, Nat.mul_comm h 2, Nat.mul_assoc 2 h w, ← Nat.mul_assoc]
  omega

theorem scan_to_scale_kernel : (2 * 28) * (2 * 28) - 28 * 28 = 3 * (28 * 28) := by
  rfl

#print axioms scan_to_scale_pyramid_drop
#print axioms scan_to_scale_kernel
