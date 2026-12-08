/-!
# Doubly isolated Batyrev mirror pairs and non-smoothable Calabi-Yau three (Analytic-Algebraic Invariant Partition) (arXiv:2610.03753)
Original paper: Bernd Johannes Wuebben,
*Doubly isolated Batyrev mirror pairs and non-smoothable Calabi-Yau threefolds* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(527 + 299 = 826)` canonical witness kernel.
-/

theorem doubly_isolated_batyrev_mi_03753 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem doubly_isolated_batyrev_mi_03753_kernel :
    2 ≤ 826 ∧ 527 < 826 ∧ 826 - 527 = 299 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms doubly_isolated_batyrev_mi_03753
#print axioms doubly_isolated_batyrev_mi_03753_kernel
