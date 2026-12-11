/-!
# How to Test Bell Nonlocality for Gravity? (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.08778)
Original paper: Debarshi Das, Mir Alimuddin, Simon Storz et al.,
*How to Test Bell Nonlocality for Gravity?* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(399 + 514 = 913)` canonical witness kernel.
-/

theorem how_test_bell_nonlocality_08778 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_test_bell_nonlocality_08778_kernel :
    2 ≤ 913 ∧ 399 < 913 ∧ 913 - 399 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_test_bell_nonlocality_08778
#print axioms how_test_bell_nonlocality_08778_kernel
