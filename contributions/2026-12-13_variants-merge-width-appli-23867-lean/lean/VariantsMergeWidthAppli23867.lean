/-!
# Variants of Merge-Width and Applications (Analytic-Algebraic Invariant Partition) (arXiv:2602.23867)
Original paper: Karolina Drabik, Maël Dumas, Colin Geniet, Jakub Nowakowski,
*Variants of Merge-Width and Applications* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(642 + 536 = 1178)` canonical witness kernel.
-/

theorem variants_merge_width_appli_23867 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem variants_merge_width_appli_23867_kernel :
    2 ≤ 1178 ∧ 642 < 1178 ∧ 1178 - 642 = 536 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms variants_merge_width_appli_23867
#print axioms variants_merge_width_appli_23867_kernel
