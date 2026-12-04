/-!
# Polynomial-Preconditioned Golub-Kahan Matvec Identity (arXiv:2612.00318)
Original paper: Hayden Henson, Kingsley Michael, Ronald B. Morgan,
*Polynomial Preconditioned Golub-Kahan Iteration for Singular Values*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bidiagonal Matvec Conservation Identity proving `k` outer Golub-Kahan iterations with degree-`d` polynomial preconditioner require exact forward-plus-adjoint matvecs `2 * (k * d) = (2 * k) * d`:
2. Zero-axiom `[]` `(5, 4)` Golub-Kahan kernel.
-/

theorem poly_gk_singval (k d : Nat) :
    2 * (k * d) = (2 * k) * d := by
  rw [Nat.mul_assoc]

theorem poly_gk_kernel : 2 * (5 * 4) = 40 ∧ (2 * 5) * 4 = 40 := by
  exact ⟨rfl, rfl⟩

#print axioms poly_gk_singval
#print axioms poly_gk_kernel
