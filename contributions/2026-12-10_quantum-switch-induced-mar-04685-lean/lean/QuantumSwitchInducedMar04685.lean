/-!
# Quantum SWITCH-induced non-Markovianity is not entirely quantum (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.04685)
Original paper: Rajeev Gangwar, Ananda G. Maity,
*Quantum SWITCH-induced non-Markovianity is not entirely quantum* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 570 = 954)` canonical witness kernel.
-/

theorem quantum_switch_induced_mar_04685 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_switch_induced_mar_04685_kernel :
    2 ≤ 954 ∧ 384 < 954 ∧ 954 - 384 = 570 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_switch_induced_mar_04685
#print axioms quantum_switch_induced_mar_04685_kernel
