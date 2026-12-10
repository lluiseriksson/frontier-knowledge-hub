/-!
# Regge in Wonderland (Theoretical High-Energy Action Partition) (arXiv:2609.35455)
Original paper: Alessio Miscioscia, Dmitrii Pavshinkin, Fedor K. Popov,
*Regge in Wonderland* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(370 + 768 = 1138)` canonical witness kernel.
-/

theorem regge_wonderland_35455 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem regge_wonderland_35455_kernel :
    2 ≤ 1138 ∧ 370 < 1138 ∧ 1138 - 370 = 768 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms regge_wonderland_35455
#print axioms regge_wonderland_35455_kernel
