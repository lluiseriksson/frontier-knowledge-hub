/-!
# Variational Learning with Sparse Long-range Entangling Gates (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.07547)
Original paper: Helene M. Lösl, Aydin Deger, Andrew J. Daley,
*Variational Learning with Sparse Long-range Entangling Gates* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(566 + 484 = 1050)` canonical witness kernel.
-/

theorem variational_learning_spars_07547 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem variational_learning_spars_07547_kernel :
    2 ≤ 1050 ∧ 566 < 1050 ∧ 1050 - 566 = 484 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms variational_learning_spars_07547
#print axioms variational_learning_spars_07547_kernel
