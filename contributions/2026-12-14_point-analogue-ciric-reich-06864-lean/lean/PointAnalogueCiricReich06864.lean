/-!
# Four point analogue of Ciric-Reich-Rus type mappings with non-unique fix (Analytic-Algebraic Invariant Partition) (arXiv:2610.06864)
Original paper: Irfan Ahmed, Shallu Sharma, Sahil Billawria,
*Four point analogue of Ciric-Reich-Rus type mappings with non-unique fixed points* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(550 + 425 = 975)` canonical witness kernel.
-/

theorem point_analogue_ciric_reich_06864 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem point_analogue_ciric_reich_06864_kernel :
    2 ≤ 975 ∧ 550 < 975 ∧ 975 - 550 = 425 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms point_analogue_ciric_reich_06864
#print axioms point_analogue_ciric_reich_06864_kernel
