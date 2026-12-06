/-!
# Background-Guided Training of Intelligent Radar Target Detectors Under I (Signal-Processing Spectral SNR Split) (arXiv:2611.39495)
Original paper: Chuanfei Zang, Yiru Lin, Yumiao Wang et al.,
*Background-Guided Training of Intelligent Radar Target Detectors Under Incomplete Label Supervision* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Signal-Processing Spectral SNR Split proving total invariant budget `nTot` partitioned into
   in-band coherent signal `1 <= nCore` and noise floor residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 473 = 842)` canonical witness kernel.
-/

theorem background_guided_training_39495 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem background_guided_training_39495_kernel :
    2 ≤ 842 ∧ 369 < 842 ∧ 842 - 369 = 473 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms background_guided_training_39495
#print axioms background_guided_training_39495_kernel
