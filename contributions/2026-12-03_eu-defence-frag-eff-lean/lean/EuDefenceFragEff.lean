/-!
# European Defence Procurement Fragmentation Fixed-Cost Pooling Savings (arXiv:2612.03647)
Original paper: Mattias Bergstrom, Bjoern Holste,
*Fragmentation, Cooperation, and European Defence Readiness*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fixed-cost pooling identity proving that consolidating `n >= 1` fragmented national systems of fixed development cost `F` into one joint standard saves exactly `(n - 1) * F`:
2. Zero-axiom `[]` 17-system pooling savings kernel.
-/

theorem eu_defence_pooling_savings (n F : Nat) (hn : 1 ≤ n) :
    n * F - F = (n - 1) * F := by
  conv => lhs; rw [show n = (n - 1) + 1 by omega]
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem eu_defence_kernel : 17 * 50 - 50 = 16 * 50 := by
  rfl

#print axioms eu_defence_pooling_savings
#print axioms eu_defence_kernel
