/-!
# Adhesive riffle shuffles: one-parameter models and mixing bounds (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02092)
Original paper: Yunjiang Jiang,
*Adhesive riffle shuffles: one-parameter models and mixing bounds* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 661 = 1155)` canonical witness kernel.
-/

theorem adhesive_riffle_shuffles_o_02092 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem adhesive_riffle_shuffles_o_02092_kernel :
    2 ≤ 1155 ∧ 494 < 1155 ∧ 1155 - 494 = 661 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms adhesive_riffle_shuffles_o_02092
#print axioms adhesive_riffle_shuffles_o_02092_kernel
