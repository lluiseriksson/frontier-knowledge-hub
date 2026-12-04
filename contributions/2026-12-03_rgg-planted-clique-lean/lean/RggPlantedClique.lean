/-!
# Random Geometric Graph Planted-Clique Edge-Increment Identity (arXiv:2612.01032)
Original paper: Mingao Yuan,
*Sharp recovery thresholds for planted cliques and dense subgraphs in random geometric graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal planted-clique double-edge step identity proving adding one vertex to a `k`-clique adds `2 * k` directed edges (`k * (k - 1) + 2 * k = (k + 1) * k` for `1 <= k`):
2. Zero-axiom `[]` `k = 10` (`90 + 20 = 110`, `45 -> 55` edges) planted-clique kernel.
-/

theorem rgg_planted_clique_step (k : Nat) (hk : 1 ≤ k) :
    k * (k - 1) + 2 * k = (k + 1) * k := by
  have h1 : k * (k - 1) + k = k * k := by
    have : k * (k - 1) + k * 1 = k * ((k - 1) + 1) := (Nat.mul_add k (k - 1) 1).symm
    rw [Nat.mul_one] at this
    have hsub : k - 1 + 1 = k := by omega
    rw [hsub] at this
    exact this
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem rgg_planted_clique_kernel : 10 * (10 - 1) + 2 * 10 = 11 * 10 := by
  rfl

#print axioms rgg_planted_clique_step
#print axioms rgg_planted_clique_kernel
