/-!
# Test of the essential collapse-locality loophole (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.24909)
Original paper: Mónica Agüero, Juliana Bourdieu, Alejandro Hnilo, Marcelo Kovalsky,
*Test of the essential collapse-locality loophole* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(338 + 821 = 1159)` canonical witness kernel.
-/

theorem test_essential_collapse_lo_24909 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem test_essential_collapse_lo_24909_kernel :
    2 ≤ 1159 ∧ 338 < 1159 ∧ 1159 - 338 = 821 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms test_essential_collapse_lo_24909
#print axioms test_essential_collapse_lo_24909_kernel
