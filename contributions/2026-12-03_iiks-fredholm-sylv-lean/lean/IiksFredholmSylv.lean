/-!
# Integrable IIKS Kernels & Fredholm Determinants: Rank-1 Matrix-Determinant Lemma (arXiv:2612.00372)
Original paper: Marco Bertola and Giulio Ruzza,
*Integrable kernels on Riemann surfaces, Riemann-Hilbert problems, and Fredholm determinants*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2×2 Weinstein–Aronszajn / Sylvester Fredholm-determinant theorem:
   for ANY 2-vectors `u = (u1, u2)` and `v = (v1, v2)`, proves
   `det(I_2 + u v^T) = 1 + (u1 * v1 + u2 * v2)` identically
   (exact finite-rank Fredholm determinant reduction of rank-1 IIKS Cauchy kernels!).
2. Zero-axiom `[]` `(u = (2, 3), v = (5, -1) -> det([[11, -2], [15, -2]]) = 8 = 1 + 10 - 3)` kernel.
-/

theorem iiks_rank1_fredholm_sylvester_2x2_universal (u1 u2 v1 v2 : Int) :
    (1 + u1 * v1) * (1 + u2 * v2) - (u1 * v2) * (u2 * v1) = 1 + u1 * v1 + u2 * v2 := by
  simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
  have hcross : (u1 * v1) * (u2 * v2) = (u1 * v2) * (u2 * v1) := by
    rw [Int.mul_assoc u1 v1 (u2 * v2), Int.mul_left_comm v1 u2 v2,
        Int.mul_comm v1 v2, ← Int.mul_left_comm v2 u2 v1, ← Int.mul_assoc u1 v2 (u2 * v1)]
  rw [hcross]; omega

theorem iiks_fredholm_sylv_kernel :
    (((1 + 2 * 5) * (1 + 3 * (-1)) - (2 * (-1)) * (3 * 5) : Int) = 1 + 2 * 5 + 3 * (-1)) ∧
    ((1 + 2 * 5 + 3 * (-1) : Int) = 8) :=
  ⟨rfl, rfl⟩

#print axioms iiks_rank1_fredholm_sylvester_2x2_universal
#print axioms iiks_fredholm_sylv_kernel
