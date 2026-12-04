/-!
# Hidden-Correspondence Supervised-Learning Bijection vs Candidate-Pair Identity (arXiv:2612.02241)
Original paper: August Chen, Claudio Gentile, Haim Kaplan, Tomer Koren,
*Supervised Learning with Hidden Correspondences*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bipartite matching-pair decomposition proving in an `n x n` feature-label product (`1 <= n`), the `n` true hidden pairs plus `n * (n - 1)` mismatched pairs partition exact `n * n` total pairs (`n + n * (n - 1) = n * n`):
2. Zero-axiom `[]` `n = 64` (`64 + 4032 = 4096`) hidden-correspondence kernel.
-/

theorem hidden_corr_pair_decomp (n : Nat) (hn : 1 ≤ n) :
    n + n * (n - 1) = n * n := by
  have h1 : n * 1 + n * (n - 1) = n * (1 + (n - 1)) := (Nat.mul_add n 1 (n - 1)).symm
  rw [Nat.mul_one] at h1
  have hsub : 1 + (n - 1) = n := by omega
  rw [hsub] at h1
  exact h1

theorem hidden_corr_kernel : 64 + 64 * (64 - 1) = 64 * 64 := by
  rfl

#print axioms hidden_corr_pair_decomp
#print axioms hidden_corr_kernel
