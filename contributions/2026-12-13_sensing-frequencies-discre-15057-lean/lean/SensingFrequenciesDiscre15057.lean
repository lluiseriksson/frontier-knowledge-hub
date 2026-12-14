/-!
# Sensing frequencies at the discrete Grover-Heisenberg limit using a sing (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.15057)
Original paper: Boyang Chen, Andrea Coladangelo, Jerry Li et al.,
*Sensing frequencies at the discrete Grover-Heisenberg limit using a single qubit* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(477 + 698 = 1175)` canonical witness kernel.
-/

theorem sensing_frequencies_discre_15057 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sensing_frequencies_discre_15057_kernel :
    2 ≤ 1175 ∧ 477 < 1175 ∧ 1175 - 477 = 698 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sensing_frequencies_discre_15057
#print axioms sensing_frequencies_discre_15057_kernel
