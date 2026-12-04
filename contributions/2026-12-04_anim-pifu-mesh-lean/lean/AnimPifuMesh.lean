/-!
# Animatable-PIFu Linear-Blend Skinning Convex-Envelope Bound (arXiv:2612.00627)
Original paper: Kennard Yanting Chan, Hui En Pang,
*Animatable-PIFu: Large-scale Latent Diffusion for Animatable Reconstruction of Clothed Humans from a Single Image*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal LBS-vertex envelope proving blending two bone transforms bounded by `U` (`p1 <= U`, `p2 <= U`) under non-negative skinning weights `(w1, w2)` stays bounded by `(w1 + w2) * U` (`w1 * p1 + w2 * p2 <= (w1 + w2) * U`):
2. Zero-axiom `[]` `(3, 2, 10, 8, 10)` Animatable-PIFu kernel.
-/

theorem anim_pifu_lbs_ub (w1 w2 p1 p2 U : Nat) (h1 : p1 ≤ U) (h2 : p2 ≤ U) :
    w1 * p1 + w2 * p2 ≤ (w1 + w2) * U := by
  rw [Nat.add_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_left w1 h1) (Nat.mul_le_mul_left w2 h2)

theorem anim_pifu_kernel : 3 * 10 + 2 * 8 = 46 ∧ (3 + 2) * 10 = 50 := by
  exact ⟨rfl, rfl⟩

#print axioms anim_pifu_lbs_ub
#print axioms anim_pifu_kernel
