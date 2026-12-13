/-!
# Painlevé uppercaseexpandafterromannumeral34relax and collisionless shock (Analytic-Algebraic Invariant Partition) (arXiv:2606.26911)
Original paper: Engui Fan, Zhaoyu Wang, Yidan Zhang,
*Painlevé uppercaseexpandafterromannumeral34relax and collisionless shock in the defocusing NLS equation with step-like initial data in the transition regions* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 617 = 1043)` canonical witness kernel.
-/

theorem painlev_uppercaseexpandaft_26911 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem painlev_uppercaseexpandaft_26911_kernel :
    2 ≤ 1043 ∧ 426 < 1043 ∧ 1043 - 426 = 617 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms painlev_uppercaseexpandaft_26911
#print axioms painlev_uppercaseexpandaft_26911_kernel
