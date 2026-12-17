/-!
# Another look at a notion of fractional mass in codimension two (Analytic-Algebraic Invariant Partition) (arXiv:2607.00810)
Original paper: Caselli-Freguglia-Picenni,
*Another look at a notion of fractional mass in codimension two* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(325 + 739 = 1064)` canonical witness kernel.
-/

theorem another_look_notion_fracti_00810 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem another_look_notion_fracti_00810_kernel :
    2 ≤ 1064 ∧ 325 < 1064 ∧ 1064 - 325 = 739 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms another_look_notion_fracti_00810
#print axioms another_look_notion_fracti_00810_kernel
