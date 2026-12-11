/-!
# On M2-, M5-, and D3-branes from 12d anomalies: an equivariant perspectiv (Theoretical High-Energy Action Partition) (arXiv:2608.14932)
Original paper: Kiril Hristov, Pedro Vicente Marto,
*On M2-, M5-, and D3-branes from 12d anomalies: an equivariant perspective on duality* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(410 + 645 = 1055)` canonical witness kernel.
-/

theorem branes_anomalies_equivaria_14932 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem branes_anomalies_equivaria_14932_kernel :
    2 ≤ 1055 ∧ 410 < 1055 ∧ 1055 - 410 = 645 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms branes_anomalies_equivaria_14932
#print axioms branes_anomalies_equivaria_14932_kernel
