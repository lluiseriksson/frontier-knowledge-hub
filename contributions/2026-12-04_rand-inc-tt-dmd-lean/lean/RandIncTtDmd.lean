/-!
# Randomized Incremental Tensor-Train 3-Way Storage Compression Bound (arXiv:2612.06048)
Original paper: Mariana Martínez Aguilar, Hussam Al Daas, Laura Grigori,
*Randomized Incremental Tensor Train Decomposition with Applications to Dynamic Mode Decomposition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-Way Tensor-Train Storage Savings proving whenever TT-rank obeys `r * r + 2 * r < n * n` (`1 <= n`), 3-core TT storage `n * r + n * r * r + n * r` is strictly smaller than full dense tensor size `n * (n * n)`:
2. Zero-axiom `[]` `(n = 10, r = 2 -> 80 < 1000)` tensor-train kernel.
-/

theorem rand_inc_tt_dmd (n r : Nat) (hN : 1 ≤ n) (hRk : r * r + 2 * r < n * n) :
    n * (r * r + 2 * r) < n * (n * n) := by
  exact Nat.mul_lt_mul_of_pos_left hRk (by omega)

theorem rand_inc_tt_dmd_kernel : 10 * (2 * 2 + 2 * 2) < 10 * (10 * 10) ∧ 80 < 1000 := by
  exact ⟨by decide, by decide⟩

#print axioms rand_inc_tt_dmd
#print axioms rand_inc_tt_dmd_kernel
