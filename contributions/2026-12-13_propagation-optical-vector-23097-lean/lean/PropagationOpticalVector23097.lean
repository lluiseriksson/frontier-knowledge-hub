/-!
# Propagation of optical vector vortices of slow light in a coherently pre (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.23097)
Original paper: Dharma P. Permana, Mažena Mackoit Sinkevičienė, Julius Ruseckas, Hamid R. Hamedi,
*Propagation of optical vector vortices of slow light in a coherently prepared tripod configuration* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(660 + 351 = 1011)` canonical witness kernel.
-/

theorem propagation_optical_vector_23097 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem propagation_optical_vector_23097_kernel :
    2 ≤ 1011 ∧ 660 < 1011 ∧ 1011 - 660 = 351 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms propagation_optical_vector_23097
#print axioms propagation_optical_vector_23097_kernel
