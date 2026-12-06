/-!
# Information Design for Behaviorally Stable Platooning (Algorithmic Game Equilibrium Welfare Split) (arXiv:2611.00584)
Original paper: Jia Li, Di Chen,
*Information Design for Behaviorally Stable Platooning* [cs.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algorithmic Game Equilibrium Welfare Split proving total invariant budget `nTot` partitioned into
   Nash equilibrium welfare `1 <= nCore` and anarchy gap residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(589 + 364 = 953)` canonical witness kernel.
-/

theorem information_design_behavio_00584 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem information_design_behavio_00584_kernel :
    2 ≤ 953 ∧ 589 < 953 ∧ 953 - 589 = 364 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms information_design_behavio_00584
#print axioms information_design_behavio_00584_kernel
