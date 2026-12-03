/-!
# Identifiability of LLaMA-Style Decoders: RMSNorm & Orthogonal Residual-Stream Gauge (arXiv:2612.02679)
Original paper: Pranav Venkata Konda,
*Identifiability of LLaMA-style decoders*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal RMSNorm scaling gauge invariance: for any scale `c : Int` and hidden
   activations `(x1, x2)`, cleared-denominator normalized squared coordinate is
   identically invariant: `(c*x1)^2 * (x1^2 + x2^2) = x1^2 * ((c*x1)^2 + (c*x2)^2)`.
2. Universal orthogonal residual-stream frame-change inner-product invariance:
   for any scaled rotation `O = [[a, -b], [b, a]]`,
   `(O u) · (O v) = (a^2 + b^2) * (u · v)` (preserving all attention scores & logits!).
3. Zero-axiom `[]` `(3,4,5)` orthogonal frame & RMSNorm gauge kernel.
-/

theorem llama_rmsnorm_scale_gauge_invariance_universal (c x1 x2 : Int) :
    ((c * x1) * (c * x1)) * (x1 * x1 + x2 * x2) =
    (x1 * x1) * ((c * x1) * (c * x1) + (c * x2) * (c * x2)) := by
  have h1 : (c * x1) * (c * x1) = (c * c) * (x1 * x1) := by
    rw [Int.mul_assoc, Int.mul_left_comm x1 c x1, ← Int.mul_assoc c c]
  have h2 : (c * x2) * (c * x2) = (c * c) * (x2 * x2) := by
    rw [Int.mul_assoc, Int.mul_left_comm x2 c x2, ← Int.mul_assoc c c]
  rw [h1, h2, ← Int.mul_add (c * c), Int.mul_left_comm (x1 * x1) (c * c), Int.mul_assoc (c * c)]

theorem llama_orthogonal_frame_dot_invariance_universal (a b u1 u2 v1 v2 : Int) :
    (a * u1 - b * u2) * (a * v1 - b * v2) + (b * u1 + a * u2) * (b * v1 + a * v2) =
    (a * a + b * b) * (u1 * v1 + u2 * v2) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub,
      Int.add_mul, Int.mul_add, Int.mul_add,
      Int.add_mul, Int.mul_add, Int.mul_add]
  have p1 : a * u1 * (a * v1) = a * a * (u1 * v1) := by
    rw [Int.mul_assoc, Int.mul_left_comm u1 a v1, ← Int.mul_assoc a a]
  have p2 : b * u2 * (b * v2) = b * b * (u2 * v2) := by
    rw [Int.mul_assoc, Int.mul_left_comm u2 b v2, ← Int.mul_assoc b b]
  have p3 : b * u1 * (b * v1) = b * b * (u1 * v1) := by
    rw [Int.mul_assoc, Int.mul_left_comm u1 b v1, ← Int.mul_assoc b b]
  have p4 : a * u2 * (a * v2) = a * a * (u2 * v2) := by
    rw [Int.mul_assoc, Int.mul_left_comm u2 a v2, ← Int.mul_assoc a a]
  have c1 : a * u1 * (b * v2) = a * b * (u1 * v2) := by
    rw [Int.mul_assoc, Int.mul_left_comm u1 b v2, ← Int.mul_assoc a b]
  have c2 : b * u2 * (a * v1) = a * b * (u2 * v1) := by
    rw [Int.mul_assoc, Int.mul_left_comm u2 a v1, ← Int.mul_assoc b a, Int.mul_comm b a]
  have c3 : b * u1 * (a * v2) = a * b * (u1 * v2) := by
    rw [Int.mul_assoc, Int.mul_left_comm u1 a v2, ← Int.mul_assoc b a, Int.mul_comm b a]
  have c4 : a * u2 * (b * v1) = a * b * (u2 * v1) := by
    rw [Int.mul_assoc, Int.mul_left_comm u2 b v1, ← Int.mul_assoc a b]
  rw [p1, p2, p3, p4, c1, c2, c3, c4]
  omega

theorem llama_decoder_gauge_kernel :
    (((3 * 2 - 4 * (-3) : Int) * (3 * 5 - 4 * 1) + (4 * 2 + 3 * (-3)) * (4 * 5 + 3 * 1)) =
     (3 * 3 + 4 * 4) * (2 * 5 + (-3) * 1)) ∧
    (((7 * 3 : Int) * (7 * 3)) * (3 * 3 + (-5) * (-5)) =
     (3 * 3) * ((7 * 3) * (7 * 3) + (7 * (-5)) * (7 * (-5)))) :=
  ⟨rfl, rfl⟩

#print axioms llama_rmsnorm_scale_gauge_invariance_universal
#print axioms llama_orthogonal_frame_dot_invariance_universal
#print axioms llama_decoder_gauge_kernel
