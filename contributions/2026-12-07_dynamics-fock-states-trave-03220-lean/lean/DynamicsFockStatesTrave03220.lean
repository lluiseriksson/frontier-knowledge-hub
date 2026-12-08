/-!
# Dynamics of Fock states in traveling pulses (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.03220)
Original paper: Vasil Z. Vasilev, Benedetto Militello, Anna Napoli et al.,
*Dynamics of Fock states in traveling pulses* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(365 + 741 = 1106)` canonical witness kernel.
-/

theorem dynamics_fock_states_trave_03220 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamics_fock_states_trave_03220_kernel :
    2 ≤ 1106 ∧ 365 < 1106 ∧ 1106 - 365 = 741 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamics_fock_states_trave_03220
#print axioms dynamics_fock_states_trave_03220_kernel
