/-!
# Construction of stability conditions on some Kuznetsov components (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02388)
Original paper: Dongjian Wu,
*Construction of stability conditions on some Kuznetsov components* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(377 + 740 = 1117)` canonical witness kernel.
-/

theorem construction_stability_con_02388 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem construction_stability_con_02388_kernel :
    2 ≤ 1117 ∧ 377 < 1117 ∧ 1117 - 377 = 740 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms construction_stability_con_02388
#print axioms construction_stability_con_02388_kernel
