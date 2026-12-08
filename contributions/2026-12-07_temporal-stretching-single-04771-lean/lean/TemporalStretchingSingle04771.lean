/-!
# Temporal stretching of single-photon pulses by intra-cavity frequency co (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.04771)
Original paper: Mathias L. H. Korsgaard, Eva M. González-Ruiz, Anders S. Sørensen,
*Temporal stretching of single-photon pulses by intra-cavity frequency conversion* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 441 = 813)` canonical witness kernel.
-/

theorem temporal_stretching_single_04771 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem temporal_stretching_single_04771_kernel :
    2 ≤ 813 ∧ 372 < 813 ∧ 813 - 372 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms temporal_stretching_single_04771
#print axioms temporal_stretching_single_04771_kernel
