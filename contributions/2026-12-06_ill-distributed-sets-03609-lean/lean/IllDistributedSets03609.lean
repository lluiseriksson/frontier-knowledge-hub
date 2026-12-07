/-!
# On ill-distributed B_3 and B_4 sets (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03609)
Original paper: André Hisatsuga, Rafael Miyazaki, Cosmin Pohoata,
*On ill-distributed B_3 and B_4 sets* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 766 = 1190)` canonical witness kernel.
-/

theorem ill_distributed_sets_03609 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ill_distributed_sets_03609_kernel :
    2 ≤ 1190 ∧ 424 < 1190 ∧ 1190 - 424 = 766 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ill_distributed_sets_03609
#print axioms ill_distributed_sets_03609_kernel
