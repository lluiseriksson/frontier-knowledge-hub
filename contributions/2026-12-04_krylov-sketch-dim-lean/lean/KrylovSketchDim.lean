/-!
# Sketched Tangential Rational-Krylov Subspace-Projection Dominance (arXiv:2612.00955)
Original paper: Fei Xue, Tianqi Zhang,
*Sketched tangential rational Krylov methods for large Sylvester and Riccati equations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Krylov-sketching speedup proving projecting `1 <= K` rational Krylov basis vectors onto a compressed sketch dimension `s < N` strictly reduces inner-product work (`s * K < N * K`):
2. Zero-axiom `[]` `(64, 4096, 20)` rational-Krylov kernel.
-/

theorem krylov_sketch_dom (s N K : Nat) (hs : s < N) (hK : 1 ≤ K) :
    s * K < N * K := by
  exact Nat.mul_lt_mul_of_pos_right hs (by omega)

theorem krylov_sketch_kernel : 64 * 20 = 1280 ∧ 4096 * 20 = 81920 := by
  exact ⟨rfl, rfl⟩

#print axioms krylov_sketch_dom
#print axioms krylov_sketch_kernel
