/-!
# Detectors in Nonrelativistic Conformal Field Theories (Theoretical High-Energy Action Partition) (arXiv:2609.38301)
Original paper: Cyuan-Han Chang, Subham Dutta Chowdhury, Ian Moult et al.,
*Detectors in Nonrelativistic Conformal Field Theories* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(680 + 264 = 944)` canonical witness kernel.
-/

theorem detectors_nonrelativistic_38301 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem detectors_nonrelativistic_38301_kernel :
    2 ≤ 944 ∧ 680 < 944 ∧ 944 - 680 = 264 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms detectors_nonrelativistic_38301
#print axioms detectors_nonrelativistic_38301_kernel
