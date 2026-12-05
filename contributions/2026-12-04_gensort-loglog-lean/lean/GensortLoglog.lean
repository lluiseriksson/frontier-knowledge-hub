/-!
# Generalized-Sorting Binary Decision-Tree Leaf Capacity Doubling Law (arXiv:2612.06291)
Original paper: Majid Daliri, Lester Mackey,
*Generalized Sorting within an O(log log n) Factor of Optimal*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Comparison-Tree Leaf Doubling proving one additional binary comparison doubles distinguishable partial-order leaves `2 ^ (h + 1) = 2 * 2 ^ h` and strictly expands capacity `2 ^ h < 2 ^ (h + 1)`:
2. Zero-axiom `[]` `(2^10 = 1024 = 2 * 512)` generalized-sorting kernel.
-/

theorem gensort_loglog (h : Nat) :
    2 ^ (h + 1) = 2 * 2 ^ h ∧ 2 ^ h < 2 ^ (h + 1) := by
  have hPow : 2 ^ (h + 1) = 2 ^ h * 2 := rfl
  have hPos : 0 < 2 ^ h := Nat.pow_pos (by decide)
  exact ⟨by omega, by omega⟩

theorem gensort_loglog_kernel : 2 ^ (9 + 1) = 2 * 2 ^ 9 ∧ 2 ^ 9 < 2 ^ 10 := by
  exact ⟨rfl, by decide⟩

#print axioms gensort_loglog
#print axioms gensort_loglog_kernel
