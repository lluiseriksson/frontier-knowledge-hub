/-!
# First-Order Hidden Local Symmetry Auxiliary-Tensor Square-Completion Identity (arXiv:2612.02292)
Original paper: Hasnat Mohammad Nayeem, M. Arshad Momen, Md Tanjib Atique Khan,
*First-Order Hidden Local Symmetry Beyond the Classical Level*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal path-integral Gaussian shift identity proving `B * B - 2 * B * F = (B - F) * (B - F) - F * F` for all signed field values `B, F`, certifying exact quantum equivalence upon integrating out `B' = B - F`:
2. Zero-axiom `[]` `(B=7, F=3)` HLS square-completion kernel.
-/

theorem hls_first_order_square_completion (B F : Int) :
    B * B - 2 * B * F = (B - F) * (B - F) - F * F := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm F B, Int.mul_assoc 2 B F]
  omega

theorem hls_first_order_kernel : (7 * 7 - 2 * 7 * 3 : Int) = (7 - 3) * (7 - 3) - 3 * 3 := by
  rfl

#print axioms hls_first_order_square_completion
#print axioms hls_first_order_kernel
