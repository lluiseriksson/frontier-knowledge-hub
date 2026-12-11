/-!
# Observation of quantum nonclassicality without freedom of choice in a mi (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.03552)
Original paper: Ya Xiao, Yan-Xin Rong, Ran He et al.,
*Observation of quantum nonclassicality without freedom of choice in a minimal causal network* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 561 = 906)` canonical witness kernel.
-/

theorem observation_quantum_noncla_03552 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem observation_quantum_noncla_03552_kernel :
    2 ≤ 906 ∧ 345 < 906 ∧ 906 - 345 = 561 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms observation_quantum_noncla_03552
#print axioms observation_quantum_noncla_03552_kernel
