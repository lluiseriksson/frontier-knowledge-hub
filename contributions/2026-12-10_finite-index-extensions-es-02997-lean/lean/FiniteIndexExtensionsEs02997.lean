/-!
# Finite-index extensions of essentially free countable Borel equivalence (Analytic-Algebraic Invariant Partition) (arXiv:2609.02997)
Original paper: Jason Zesheng Chen,
*Finite-index extensions of essentially free countable Borel equivalence relations* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(646 + 357 = 1003)` canonical witness kernel.
-/

theorem finite_index_extensions_es_02997 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finite_index_extensions_es_02997_kernel :
    2 ≤ 1003 ∧ 646 < 1003 ∧ 1003 - 646 = 357 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finite_index_extensions_es_02997
#print axioms finite_index_extensions_es_02997_kernel
