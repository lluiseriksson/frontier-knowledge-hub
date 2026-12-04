/-!
# 4K4World 2x-Spatial-Resolution Exact 4x-Pixel Scaling Identity (arXiv:2612.01299)
Original paper: Weiyi Xue, Jialiang Chen, Jiahao Lu, Yuanhao Su, Siqi Li, Yulou Liu,
*4K4World: Photorealistic Feed-Forward 3D Gaussian Splatting at 4K Resolution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4K resolution scaling identity proving doubling both image width and height yields exact 4x rendered pixel area (`(2 * W) * (2 * H) = 4 * (W * H)`):
2. Zero-axiom `[]` `(1920, 1080)` 4K4World kernel.
-/

theorem world4k_pixel_quad (W H : Nat) :
    (2 * W) * (2 * H) = 4 * (W * H) := by
  have h1 : (2 * W) * (2 * H) = 2 * (W * (2 * H)) := Nat.mul_assoc 2 W (2 * H)
  have h2 : W * (2 * H) = 2 * (W * H) := by
    rw [← Nat.mul_assoc, Nat.mul_comm W 2, Nat.mul_assoc]
  rw [h1, h2, ← Nat.mul_assoc]

theorem world4k_kernel : (2 * 1920) * (2 * 1080) = 8294400 ∧ 4 * (1920 * 1080) = 8294400 := by
  exact ⟨rfl, rfl⟩

#print axioms world4k_pixel_quad
#print axioms world4k_kernel
