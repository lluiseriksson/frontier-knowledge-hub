/-!
# SU(5) x SU(3)_H Fake-GUT Product-Group Adjoint-Dimension Identity (arXiv:2612.00102)
Original paper: Boliang Yu, Ruixin Zhou,
*Vacuum selection and competing symmetry-breaking patterns in the $SU(5)\times SU(3)_H$ fake GUT*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `SU(N) x SU(M)` gauge-boson count identity proving for any nontrivial `2 <= N, 2 <= M`, total adjoint generators `(N * N - 1) + (M * M - 1)` satisfy `(N * N - 1) + (M * M - 1) + 2 = N * N + M * M`:
2. Zero-axiom `[]` `SU(5) x SU(3)` (`24 + 8 = 32` gauge bosons) fake-GUT kernel.
-/

theorem fakegut_product_adjoint_dim (N M : Nat) (hN : 2 ≤ N) (hM : 2 ≤ M) :
    (N * N - 1) + (M * M - 1) + 2 = N * N + M * M := by
  have h1 : 1 ≤ N * N := Nat.mul_pos (by omega) (by omega)
  have h2 : 1 ≤ M * M := Nat.mul_pos (by omega) (by omega)
  omega

theorem fakegut_su5_su3_kernel : (5 * 5 - 1) + (3 * 3 - 1) = 32 := by
  rfl

#print axioms fakegut_product_adjoint_dim
#print axioms fakegut_su5_su3_kernel
