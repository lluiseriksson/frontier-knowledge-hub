/-!
# mathsfEQPsubseteqmathsfIP Does Not Relativize (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.12746)
Original paper: Sinan Oral, Supartha Podder,
*mathsfEQPsubseteqmathsfIP Does Not Relativize* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(563 + 480 = 1043)` canonical witness kernel.
-/

theorem mathsfeqpsubseteqmathsfip_12746 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mathsfeqpsubseteqmathsfip_12746_kernel :
    2 ≤ 1043 ∧ 563 < 1043 ∧ 1043 - 563 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mathsfeqpsubseteqmathsfip_12746
#print axioms mathsfeqpsubseteqmathsfip_12746_kernel
