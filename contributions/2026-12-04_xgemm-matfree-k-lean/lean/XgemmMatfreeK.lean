/-!
# xgemm Matrix-Free Kernel Linear-vs-Quadratic Memory Dominance (arXiv:2612.00062)
Original paper: Julio Candanedo,
*xgemm: Matrix-Free Gaussian and Time-Delay Kernel Operations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Matrix-Free Memory Dominance proving for any problem size `n >= 2`, linear vector storage `n` strictly dominates materialized dense Gram matrix `n * n` (`n < n * n`):
2. Zero-axiom `[]` `(64)` xgemm-memory kernel.
-/

theorem xgemm_matfree_k (n : Nat) (hn : 2 ≤ n) :
    n < n * n := by
  have h1 : n * 2 ≤ n * n := Nat.mul_le_mul_left n hn
  have h2 : n + n = n * 2 := by
    rw [Nat.mul_comm, Nat.two_mul]
  omega

theorem xgemm_matfree_kernel : 64 < 64 * 64 ∧ 64 * 64 = 4096 := by
  exact ⟨by decide, rfl⟩

#print axioms xgemm_matfree_k
#print axioms xgemm_matfree_kernel
