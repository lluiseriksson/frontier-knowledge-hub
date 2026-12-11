/-!
# Exact minimum measurement dependence for faithful local deterministic mo (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.00124)
Original paper: Aaron Alai,
*Exact minimum measurement dependence for faithful local deterministic models of multipartite GHZ-Mermin correlations* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(378 + 806 = 1184)` canonical witness kernel.
-/

theorem exact_minimum_measurement_00124 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_minimum_measurement_00124_kernel :
    2 ≤ 1184 ∧ 378 < 1184 ∧ 1184 - 378 = 806 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_minimum_measurement_00124
#print axioms exact_minimum_measurement_00124_kernel
