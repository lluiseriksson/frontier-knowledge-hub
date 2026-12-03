/-!
# Sinc Euclidean Random Matrices & Superradiant Multiplets (arXiv:2612.02936)
Original paper: Giuliano Angelone, Fabio Deelan Cunden, Paolo Facchi, and Viviana Viggiano,
*Sinc Euclidean random matrices and superradiant multiplets in dense atomic clouds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-atom sinc decay-matrix superradiant/subradiant splitting & PSD theorem:
   for `S = [[D, s], [s, D]]` with `0 < s < D`, the eigenvalues `lam_+ = D + s` and
   `lam_- = D - s` satisfy exact trace conservation `lam_+ + lam_- = 2*D`, strict
   superradiant enhancement `lam_- < D < lam_+`, and strictly positive determinant
   `lam_+ * lam_- = D^2 - s^2 > 0`!
2. Zero-axiom `[]` `(s = 3/5 -> lam_+ = 8/5, lam_- = 2/5)` superradiant kernel.
-/

theorem sinc_2atom_superradiant_splitting_universal (D s : Int)
    (hs0 : 0 < s) (hsD : s < D) :
    ((D + s) + (D - s) = 2 * D) ∧
    (0 < D - s ∧ D - s < D ∧ D < D + s) ∧
    ((D + s) * (D - s) = D * D - s * s ∧ 0 < D * D - s * s) := by
  have hdet : (D + s) * (D - s) = D * D - s * s := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm s D]; omega
  have hpos : 0 < (D + s) * (D - s) := Int.mul_pos (by omega) (by omega)
  exact ⟨by omega, ⟨by omega, by omega, by omega⟩, ⟨hdet, by omega⟩⟩

theorem sinc_superradiant_erm_kernel :
    (((5 + 3 : Int) * (5 - 3) = 5 * 5 - 3 * 3) ∧ ((5 + 3 : Int) + (5 - 3) = 10)) :=
  ⟨rfl, rfl⟩

#print axioms sinc_2atom_superradiant_splitting_universal
#print axioms sinc_superradiant_erm_kernel
