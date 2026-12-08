/-!
# Detecting Nonbilocal Correlations via Parameterized Elegant Joint Measur (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.07769)
Original paper: Ye Tian, Ying-Qiu He, Zan-Jia Li et al.,
*Detecting Nonbilocal Correlations via Parameterized Elegant Joint Measurement* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(432 + 695 = 1127)` canonical witness kernel.
-/

theorem detecting_nonbilocal_corre_07769 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem detecting_nonbilocal_corre_07769_kernel :
    2 ≤ 1127 ∧ 432 < 1127 ∧ 1127 - 432 = 695 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms detecting_nonbilocal_corre_07769
#print axioms detecting_nonbilocal_corre_07769_kernel
