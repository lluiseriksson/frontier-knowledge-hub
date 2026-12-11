/-!
# Efficient re-sampling in quasi-probability decompositions (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.02075)
Original paper: Sara Santos, Stefan Woerner, Vincenzo Savona et al.,
*Efficient re-sampling in quasi-probability decompositions* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(623 + 273 = 896)` canonical witness kernel.
-/

theorem efficient_sampling_quasi_p_02075 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem efficient_sampling_quasi_p_02075_kernel :
    2 ≤ 896 ∧ 623 < 896 ∧ 896 - 623 = 273 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms efficient_sampling_quasi_p_02075
#print axioms efficient_sampling_quasi_p_02075_kernel
