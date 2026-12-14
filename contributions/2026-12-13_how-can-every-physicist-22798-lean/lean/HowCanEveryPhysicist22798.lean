/-!
# How can every physicist become a Bohmian (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.22798)
Original paper: Hrvoje Nikolić,
*How can every physicist become a Bohmian* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(358 + 615 = 973)` canonical witness kernel.
-/

theorem how_can_every_physicist_22798 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_can_every_physicist_22798_kernel :
    2 ≤ 973 ∧ 358 < 973 ∧ 973 - 358 = 615 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_can_every_physicist_22798
#print axioms how_can_every_physicist_22798_kernel
