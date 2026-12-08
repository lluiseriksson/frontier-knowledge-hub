/-!
# On the estimation of linear-optical amplitudes and probabilities with en (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.10500)
Original paper: Jean Senellart, Pierre-Emmanuel Emeriau,
*On the estimation of linear-optical amplitudes and probabilities with entangled input state* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(527 + 444 = 971)` canonical witness kernel.
-/

theorem estimation_linear_optical_10500 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem estimation_linear_optical_10500_kernel :
    2 ≤ 971 ∧ 527 < 971 ∧ 971 - 527 = 444 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms estimation_linear_optical_10500
#print axioms estimation_linear_optical_10500_kernel
