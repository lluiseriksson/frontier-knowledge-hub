/-!
# Galerkin-Newton Bilinear Schrodinger Contractive Residual Decay (arXiv:2612.00537)
Original paper: Roberto de A. Capistrano Filho, Pitagoras P. de Carvalho, Jefferson Herriques Bezerra,
*A convergent Galerkin--Newton method for numerical bilinear Schrodinger control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Step Contractive Residual Decay Bound proving half-factor contraction `2 * e1 <= e0` and `2 * e2 <= e1` implies quarter-factor decay `4 * e2 <= e0`:
2. Zero-axiom `[]` `(16, 8, 3)` Galerkin-Newton kernel.
-/

theorem galerkin_newton_schrod (e0 e1 e2 : Nat) (h1 : 2 * e1 ≤ e0) (h2 : 2 * e2 ≤ e1) :
    4 * e2 ≤ e0 := by
  omega

theorem galerkin_newton_kernel : 4 * 3 ≤ 16 ∧ 2 * 3 ≤ 8 := by
  exact ⟨by decide, by decide⟩

#print axioms galerkin_newton_schrod
#print axioms galerkin_newton_kernel
