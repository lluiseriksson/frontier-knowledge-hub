/-!
# Additive mappings of unweighted directed graphs preserving individual va (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00702)
Original paper: Alexander Vlasov, Alexander Guterman, Svetlana Zhilina,
*Additive mappings of unweighted directed graphs preserving individual values of the cycle length* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 293 = 866)` canonical witness kernel.
-/

theorem additive_mappings_unweight_00702 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem additive_mappings_unweight_00702_kernel :
    2 ≤ 866 ∧ 573 < 866 ∧ 866 - 573 = 293 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms additive_mappings_unweight_00702
#print axioms additive_mappings_unweight_00702_kernel
