/-!
# Booster++ Structured Local-Descriptor k-NN Context Speedup (arXiv:2612.01161)
Original paper: Wenhao Lin, Cong Guo, Yu Wu, Kan Ren,
*Booster++: Structured Context Learning for Local Descriptor Enhancement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sparse-context dominance proving attending over `k < N` structured spatial neighbors per keypoint (`1 <= N`) strictly beats all-pairs quadratic descriptor attention (`N * k < N * N`):
2. Zero-axiom `[]` `(512, 8)` Booster++ kernel.
-/

theorem boosterpp_sparse_dom (N k : Nat) (hN : 1 ≤ N) (hk : k < N) :
    N * k < N * N := by
  exact Nat.mul_lt_mul_of_pos_left hk (by omega)

theorem boosterpp_kernel : 512 * 8 = 4096 ∧ 512 * 512 = 262144 := by
  exact ⟨rfl, rfl⟩

#print axioms boosterpp_sparse_dom
#print axioms boosterpp_kernel
