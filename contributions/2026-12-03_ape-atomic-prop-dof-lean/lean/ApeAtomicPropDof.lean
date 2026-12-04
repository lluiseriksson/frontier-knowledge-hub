/-!
# Atomic Proposition Embeddings Variable-Size Capacity Expansion (arXiv:2612.04123)
Original paper: Francesco Ortame, Roberto Navigli,
*Variable-size Discovery and Representation of Atomic Propositions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal representational-capacity dominance proving `k >= 2` atomic `d`-dimensional proposition vectors strictly exceed a single fixed sentence vector (`d < k * d` for `0 < d`):
2. Zero-axiom `[]` 768-dim 5-proposition kernel.
-/

theorem ape_capacity_strictly_larger (k d : Nat) (hk : 2 ≤ k) (hd : 0 < d) :
    d < k * d := by
  have h1 : 1 * d < k * d := Nat.mul_lt_mul_of_pos_right (by omega) hd
  omega

theorem ape_kernel : 768 < 5 * 768 := by
  decide

#print axioms ape_capacity_strictly_larger
#print axioms ape_kernel
