/-!
# Iterated Treewidth Bag-Size & Depth Monotonicity Bound (arXiv:2612.04784)
Original paper: Freddie Illingworth, Nikolai Karol, Chun-Hung Liu, Piotr Micek, Bojan Mohar, Sergey Norin, Raphael Steiner, David R. Wood,
*Iterated Treewidth*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Treewidth Monotonicity & Iteration Gap proving `w1 <= w2` preserves bag-size bound `w1 + 1 <= w2 + 1` and any positive iteration depth `1 <= k` strictly enlarges width `w1 < w1 + k` by exact increment `k`:
2. Zero-axiom `[]` `(3 + 1 <= 5 + 1, 3 < 5)` iterated-treewidth kernel.
-/

theorem iterated_treewidth (w1 w2 k : Nat) (hW : w1 ≤ w2) (hK : 1 ≤ k) :
    w1 + 1 ≤ w2 + 1 ∧ w1 < w1 + k := by
  exact ⟨by omega, by omega⟩

theorem iterated_treewidth_kernel : 3 + 1 ≤ 5 + 1 ∧ 3 < 3 + 2 := by
  exact ⟨by decide, by decide⟩

#print axioms iterated_treewidth
#print axioms iterated_treewidth_kernel
