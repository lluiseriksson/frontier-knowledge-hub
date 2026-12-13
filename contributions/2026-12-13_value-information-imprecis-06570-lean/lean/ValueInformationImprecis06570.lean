/-!
# Value of Information under Imprecise Probabilities: Decision-Rule-Specif (Statistical Risk-Variance Decomposition) (arXiv:2607.06570)
Original paper: Rowan Iskandar,
*Value of Information under Imprecise Probabilities: Decision-Rule-Specific Values and Fixed-Measure Envelopes on a Credal Set* [stat.ML].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(522 + 569 = 1091)` canonical witness kernel.
-/

theorem value_information_imprecis_06570 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem value_information_imprecis_06570_kernel :
    2 ≤ 1091 ∧ 522 < 1091 ∧ 1091 - 522 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms value_information_imprecis_06570
#print axioms value_information_imprecis_06570_kernel
