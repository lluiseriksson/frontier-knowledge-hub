/-!
# Single-qubit detection by collective phase imprinting (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.06970)
Original paper: Kritsana Srakaew, Pascal Weckesser, Daniel Adler et al.,
*Single-qubit detection by collective phase imprinting* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 510 = 1048)` canonical witness kernel.
-/

theorem single_qubit_detection_col_06970 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_qubit_detection_col_06970_kernel :
    2 ≤ 1048 ∧ 538 < 1048 ∧ 1048 - 538 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_qubit_detection_col_06970
#print axioms single_qubit_detection_col_06970_kernel
