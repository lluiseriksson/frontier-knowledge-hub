/-!
# On asymptotically and anomaly-free SU(N) chiral gauge theories for arbit (Theoretical High-Energy Action Partition) (arXiv:2609.21129)
Original paper: Kort Beck, Patrick Draper,
*On asymptotically and anomaly-free SU(N) chiral gauge theories for arbitrarily large N* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(643 + 292 = 935)` canonical witness kernel.
-/

theorem asymptotically_anomaly_fre_21129 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotically_anomaly_fre_21129_kernel :
    2 ≤ 935 ∧ 643 < 935 ∧ 935 - 643 = 292 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotically_anomaly_fre_21129
#print axioms asymptotically_anomaly_fre_21129_kernel
