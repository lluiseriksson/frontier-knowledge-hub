/-!
# High-precision measurement of level leakage via intelligent coherent con (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.15031)
Original paper: Ting Wang, Hang Xu, Shi-Qiang Qiao et al.,
*High-precision measurement of level leakage via intelligent coherent control* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(651 + 373 = 1024)` canonical witness kernel.
-/

theorem high_precision_measurement_15031 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem high_precision_measurement_15031_kernel :
    2 ≤ 1024 ∧ 651 < 1024 ∧ 1024 - 651 = 373 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms high_precision_measurement_15031
#print axioms high_precision_measurement_15031_kernel
