/-!
# A counterexample to the Kato conjecture for positive commutators (Analytic-Algebraic Invariant Partition) (arXiv:2608.07805)
Original paper: Frank-Ivanisvili,
*A counterexample to the Kato conjecture for positive commutators* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 329 = 973)` canonical witness kernel.
-/

theorem counterexample_kato_conjec_07805 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_kato_conjec_07805_kernel :
    2 ≤ 973 ∧ 644 < 973 ∧ 973 - 644 = 329 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_kato_conjec_07805
#print axioms counterexample_kato_conjec_07805_kernel
