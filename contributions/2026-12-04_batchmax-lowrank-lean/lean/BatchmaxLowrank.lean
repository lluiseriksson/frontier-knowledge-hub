/-!
# BatchMax Low-Rank Factorization Parameter-Compression Bound (arXiv:2612.00508)
Original paper: Kevin S. Miller, Luke Stovall,
*BatchMax Sampling for Low-rank Factorization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal square low-rank compression theorem proving for every dimension `n` and rank `r` satisfying `2 * r < n` (`1 <= n`), factorized storage `r * (n + n)` is strictly smaller than dense storage `n * n`:
2. Zero-axiom `[]` `(n=64, r=8 -> 1024 < 4096)` BatchMax kernel.
-/

theorem batchmax_lowrank_compress (n r : Nat) (hn : 1 ≤ n) (hr : 2 * r < n) :
    r * (n + n) < n * n := by
  have h1 : r * (n + n) = (2 * r) * n := by
    rw [Nat.mul_add]
    have : 2 * r * n = r * n + r * n := by
      have h2 : 2 * r = r + r := by omega
      rw [h2, Nat.add_mul]
    omega
  rw [h1]
  exact Nat.mul_lt_mul_of_pos_right hr (by omega)

theorem batchmax_lowrank_kernel : 8 * (64 + 64) = 1024 ∧ 64 * 64 = 4096 := by
  exact ⟨rfl, rfl⟩

#print axioms batchmax_lowrank_compress
#print axioms batchmax_lowrank_kernel
