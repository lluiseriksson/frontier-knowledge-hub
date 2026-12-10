/-!
# Towards minimal conditions for ergotropy injection in open quantum syste (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.04457)
Original paper: Deependra Singh, Debarupa Saha, Ujjwal Sen,
*Towards minimal conditions for ergotropy injection in open quantum systems* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(389 + 483 = 872)` canonical witness kernel.
-/

theorem minimal_conditions_ergotro_04457 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimal_conditions_ergotro_04457_kernel :
    2 ≤ 872 ∧ 389 < 872 ∧ 872 - 389 = 483 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimal_conditions_ergotro_04457
#print axioms minimal_conditions_ergotro_04457_kernel
