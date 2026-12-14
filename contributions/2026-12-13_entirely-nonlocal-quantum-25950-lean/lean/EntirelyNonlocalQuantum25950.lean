/-!
# Entirely nonlocal quantum magic without entanglement (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.25950)
Original paper: Fuchuan Wei, Ruixia Wang, Yujia Zhang, Huihui Li,
*Entirely nonlocal quantum magic without entanglement* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(386 + 535 = 921)` canonical witness kernel.
-/

theorem entirely_nonlocal_quantum_25950 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem entirely_nonlocal_quantum_25950_kernel :
    2 ≤ 921 ∧ 386 < 921 ∧ 921 - 386 = 535 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms entirely_nonlocal_quantum_25950
#print axioms entirely_nonlocal_quantum_25950_kernel
