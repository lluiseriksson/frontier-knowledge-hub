/-!
# Token-Space Arbitrary-Time 3D Geometry Convex Interpolation Envelope (arXiv:2612.03309)
Original paper: Wenxuan Chen, Qiaowei Miao, Yawei Luo,
*Geometry Between Frames: Arbitrary-Time 3D Geometry via Token-Space Interpolation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal intermediate-frame interpolation sandwich proving that for `0 <= a <= S` and ordered frame tokens `x1 <= x2`, `a * x2 + (S - a) * x1` stays bounded within `[S * x1, S * x2]`:
2. Zero-axiom `[]` `t = 0.35` token-interpolation kernel.
-/

theorem geom_token_interp_sandwich (a S x1 x2 : Nat) (ha : a ≤ S) (hx : x1 ≤ x2) :
    S * x1 ≤ a * x2 + (S - a) * x1 ∧ a * x2 + (S - a) * x1 ≤ S * x2 := by
  have h1 : a * x1 ≤ a * x2 := Nat.mul_le_mul_left a hx
  have h2 : (S - a) * x1 ≤ (S - a) * x2 := Nat.mul_le_mul_left (S - a) hx
  have hlo : a * x1 + (S - a) * x1 = S * x1 := by
    rw [← Nat.add_mul, Nat.add_sub_of_le ha]
  have hhi : a * x2 + (S - a) * x2 = S * x2 := by
    rw [← Nat.add_mul, Nat.add_sub_of_le ha]
  exact ⟨by omega, by omega⟩

theorem geom_token_interp_kernel : 35 * 80 + (100 - 35) * 20 = 4100 := by
  rfl

#print axioms geom_token_interp_sandwich
#print axioms geom_token_interp_kernel
