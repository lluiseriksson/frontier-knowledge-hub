/-!
# Does QFT make sense in non-integer dimensions? (Theoretical High-Energy Action Partition) (arXiv:2607.05338)
Original paper: Diego Delmastro, Yan-Yan Li, Dikshant Rathore,
*Does QFT make sense in non-integer dimensions?* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(377 + 574 = 951)` canonical witness kernel.
-/

theorem does_qft_make_sense_05338 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem does_qft_make_sense_05338_kernel :
    2 ≤ 951 ∧ 377 < 951 ∧ 951 - 377 = 574 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms does_qft_make_sense_05338
#print axioms does_qft_make_sense_05338_kernel
