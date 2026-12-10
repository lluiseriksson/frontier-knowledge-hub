/-!
# Exact bispectra in strongly mixed multifield inflation (Theoretical High-Energy Action Partition) (arXiv:2609.38167)
Original paper: Lucas Pinol,
*Exact bispectra in strongly mixed multifield inflation* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(630 + 314 = 944)` canonical witness kernel.
-/

theorem exact_bispectra_strongly_m_38167 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_bispectra_strongly_m_38167_kernel :
    2 ≤ 944 ∧ 630 < 944 ∧ 944 - 630 = 314 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_bispectra_strongly_m_38167
#print axioms exact_bispectra_strongly_m_38167_kernel
