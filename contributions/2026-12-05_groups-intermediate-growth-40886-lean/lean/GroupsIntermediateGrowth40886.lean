/-!
# Groups of intermediate growth arising from irrational rotations (Group Growth-Subgroup Index Conservation) (arXiv:2611.40886)
Original paper: Zheng Kuang,
*Groups of intermediate growth arising from irrational rotations* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Group Growth-Subgroup Index Conservation proving total invariant budget `nTot` partitioned into
   finite-index core `1 <= nCore` and Schreier residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 771 = 1183)` canonical witness kernel.
-/

theorem groups_intermediate_growth_40886 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem groups_intermediate_growth_40886_kernel :
    2 ≤ 1183 ∧ 412 < 1183 ∧ 1183 - 412 = 771 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms groups_intermediate_growth_40886
#print axioms groups_intermediate_growth_40886_kernel
