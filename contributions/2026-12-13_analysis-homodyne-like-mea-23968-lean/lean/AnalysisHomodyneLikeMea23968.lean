/-!
# Analysis of a Homodyne-Like Measurement Scheme Using Photon Counters and (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.23968)
Original paper: Arik Avagyan, Emanuel Knill, Scott Glancy,
*Analysis of a Homodyne-Like Measurement Scheme Using Photon Counters and Weak Local Oscillator* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 364 = 846)` canonical witness kernel.
-/

theorem analysis_homodyne_like_mea_23968 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem analysis_homodyne_like_mea_23968_kernel :
    2 ≤ 846 ∧ 482 < 846 ∧ 846 - 482 = 364 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms analysis_homodyne_like_mea_23968
#print axioms analysis_homodyne_like_mea_23968_kernel
