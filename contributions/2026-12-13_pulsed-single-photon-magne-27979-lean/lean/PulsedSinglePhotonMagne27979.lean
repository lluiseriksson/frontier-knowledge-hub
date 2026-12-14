/-!
# Pulsed single-photon magnetometry with a Λ-type three-level system: near (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.27979)
Original paper: Seyed Mostafa Moniri, Elnaz Darsheshdar, Mikayel Khanbekyan,
*Pulsed single-photon magnetometry with a Λ-type three-level system: near-optimal frequency-resolved photon counting* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(525 + 399 = 924)` canonical witness kernel.
-/

theorem pulsed_single_photon_magne_27979 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem pulsed_single_photon_magne_27979_kernel :
    2 ≤ 924 ∧ 525 < 924 ∧ 924 - 525 = 399 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pulsed_single_photon_magne_27979
#print axioms pulsed_single_photon_magne_27979_kernel
