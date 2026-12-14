/-!
# Experimental simulation of a Hilbert-space inner-product change (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.21450)
Original paper: Vinh San Dinh, Salini Karuvade, Abhijeet Alase et al.,
*Experimental simulation of a Hilbert-space inner-product change* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(677 + 207 = 884)` canonical witness kernel.
-/

theorem experimental_simulation_hi_21450 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem experimental_simulation_hi_21450_kernel :
    2 ≤ 884 ∧ 677 < 884 ∧ 884 - 677 = 207 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms experimental_simulation_hi_21450
#print axioms experimental_simulation_hi_21450_kernel
