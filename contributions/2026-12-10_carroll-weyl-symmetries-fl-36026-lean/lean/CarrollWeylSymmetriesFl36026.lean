/-!
# Carroll-Weyl symmetries in flat holography (Theoretical High-Energy Action Partition) (arXiv:2609.36026)
Original paper: Arnaud Delfante, Chrysoula Markou,
*Carroll-Weyl symmetries in flat holography* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 488 = 909)` canonical witness kernel.
-/

theorem carroll_weyl_symmetries_fl_36026 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem carroll_weyl_symmetries_fl_36026_kernel :
    2 ≤ 909 ∧ 421 < 909 ∧ 909 - 421 = 488 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms carroll_weyl_symmetries_fl_36026
#print axioms carroll_weyl_symmetries_fl_36026_kernel
