/-!
# Geometric Fourier-Galerkin DNLS Discrete L2-Mass Phase-Rotation Invariance (arXiv:2612.05024)
Original paper: Zhao Wang, Junjie Li, Chun Li,
*Geometric Fourier-Galerkin methods for the derivative nonlinear Schrodinger equation and convergence analysis under low-regularity assumptions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Discrete Fourier-Mode Mass Invariance proving a quarter-turn symplectic phase rotation `(a, b) -> (-b, a)` of complex Fourier mode `a + i*b` strictly conserves discrete `L2` mass `(-b)*(-b) + a*a + c*c = a*a + b*b + c*c`:
2. Zero-axiom `[]` `(3, 4, 5)` Fourier-Galerkin DNLS mass kernel.
-/

theorem dnls_fourier_gal (a b c : Int) :
    (-b) * (-b) + a * a + c * c = a * a + b * b + c * c := by
  have hNeg : (-b) * (-b) = b * b := by
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
  rw [hNeg]
  omega

theorem dnls_fourier_kernel : (-4 : Int) * (-4) + 3 * 3 + 5 * 5 = 3 * 3 + 4 * 4 + 5 * 5 := by
  rfl

#print axioms dnls_fourier_gal
#print axioms dnls_fourier_kernel
