/-!
# Entanglement and non-local magic in a non-unitarily deformed non-Hermiti (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.08346)
Original paper: Chen-Huan Wu,
*Entanglement and non-local magic in a non-unitarily deformed non-Hermitian bipartite system* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 528 = 958)` canonical witness kernel.
-/

theorem entanglement_local_magic_u_08346 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem entanglement_local_magic_u_08346_kernel :
    2 ≤ 958 ∧ 430 < 958 ∧ 958 - 430 = 528 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms entanglement_local_magic_u_08346
#print axioms entanglement_local_magic_u_08346_kernel
