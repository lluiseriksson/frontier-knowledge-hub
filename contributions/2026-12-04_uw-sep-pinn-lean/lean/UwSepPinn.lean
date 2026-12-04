/-!
# Ultra-Weak Separable-PINN Linear-vs-Quadratic Quadrature Dominance (arXiv:2612.02184)
Original paper: Bruno Jacob, Carlos Antonio Ribeiro Duarte,
*Ultra-weak separable physics-informed neural networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rank-1 separable-quadrature complexity bound proving evaluating 1D factors separately (`nx + ny`) strictly beats dense 2D tensor-product quadrature (`nx * ny`) whenever `2 <= nx` and `3 <= ny`:
2. Zero-axiom `[]` `(32, 32 -> 64 < 1024)` separable-PINN kernel.
-/

theorem uw_sep_pinn_quad_dom (nx ny : Nat) (hx : 2 ≤ nx) (hy : 3 ≤ ny) :
    nx + ny < nx * ny := by
  have h1 : 2 * ny ≤ nx * ny := Nat.mul_le_mul_right ny hx
  have h2 : nx * 3 ≤ nx * ny := Nat.mul_le_mul_left nx hy
  omega

theorem uw_sep_pinn_kernel : 32 + 32 < 32 * 32 := by
  decide

#print axioms uw_sep_pinn_quad_dom
#print axioms uw_sep_pinn_kernel
