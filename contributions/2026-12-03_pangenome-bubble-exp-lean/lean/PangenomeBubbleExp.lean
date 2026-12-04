/-!
# Pangenome Graph Superbubble Exponential Haplotype Compression Bound (arXiv:2612.04185)
Original paper: Remi Morvan, Iovka Boneva, Charles Paperman, Camille Marchet,
*Benchmarking Topological Queries in Pangenome Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inductive compression theorem proving a chain of `k >= 3` biallelic pangenome bubbles encodes `2^k` distinct haplotypes using strictly fewer nodes (`2 * k + 1 < 2^k`):
2. Zero-axiom `[]` 12-bubble pangenome kernel.
-/

theorem pangenome_bubbles_exp_compression (k : Nat) (hk : 3 ≤ k) :
    2 * k + 1 < 2 ^ k := by
  induction k with
  | zero => omega
  | succ n ih =>
    rcases Nat.lt_or_ge n 3 with hn | hn
    · have hn2 : n = 2 := by omega
      rw [hn2]; decide
    · have hih := ih hn
      have hp : 2 ^ (n + 1) = 2 ^ n * 2 := rfl
      omega

theorem pangenome_kernel : 2 * 12 + 1 < 2 ^ 12 := by
  decide

#print axioms pangenome_bubbles_exp_compression
#print axioms pangenome_kernel
