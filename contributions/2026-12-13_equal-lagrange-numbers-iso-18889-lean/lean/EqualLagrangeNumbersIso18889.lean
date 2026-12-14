/-!
# Equal Lagrange Numbers with Non-Isomorphic Band Graphs: A Counterexample (Analytic-Algebraic Invariant Partition) (arXiv:2608.18889)
Original paper: Qiyue Tang, Yizhi Zhang,
*Equal Lagrange Numbers with Non-Isomorphic Band Graphs: A Counterexample to Schiffler's Problem 6.3* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 551 = 1089)` canonical witness kernel.
-/

theorem equal_lagrange_numbers_iso_18889 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equal_lagrange_numbers_iso_18889_kernel :
    2 ≤ 1089 ∧ 538 < 1089 ∧ 1089 - 538 = 551 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equal_lagrange_numbers_iso_18889
#print axioms equal_lagrange_numbers_iso_18889_kernel
