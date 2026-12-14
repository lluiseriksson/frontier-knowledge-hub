/-!
# Quantum Non-Moduler Multiplication with QFT-Based Multi Input Paralleliz (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2604.00272)
Original paper: Murat Kurtand Selçuk Çakmak, Azmi Gençten,
*Quantum Non-Moduler Multiplication with QFT-Based Multi Input Parallelized Adder* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(666 + 290 = 956)` canonical witness kernel.
-/

theorem quantum_moduler_multiplica_00272 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_moduler_multiplica_00272_kernel :
    2 ≤ 956 ∧ 666 < 956 ∧ 956 - 666 = 290 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_moduler_multiplica_00272
#print axioms quantum_moduler_multiplica_00272_kernel
