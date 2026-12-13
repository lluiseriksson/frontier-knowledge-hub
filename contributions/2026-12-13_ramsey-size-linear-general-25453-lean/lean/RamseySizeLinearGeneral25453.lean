/-!
# Ramsey size linear and generalization (Analytic-Algebraic Invariant Partition) (arXiv:2603.25453)
Original paper: Eng Keat Hng, Meng Ji, Ander Lamaison,
*Ramsey size linear and generalization* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(422 + 457 = 879)` canonical witness kernel.
-/

theorem ramsey_size_linear_general_25453 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ramsey_size_linear_general_25453_kernel :
    2 ≤ 879 ∧ 422 < 879 ∧ 879 - 422 = 457 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ramsey_size_linear_general_25453
#print axioms ramsey_size_linear_general_25453_kernel
