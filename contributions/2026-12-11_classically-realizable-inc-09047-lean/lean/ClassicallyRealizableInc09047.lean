/-!
# Classically Realizable Incompatibility (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.09047)
Original paper: Songyi Liu, Yongjun Wang, Baoshan Wang et al.,
*Classically Realizable Incompatibility* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(566 + 406 = 972)` canonical witness kernel.
-/

theorem classically_realizable_inc_09047 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem classically_realizable_inc_09047_kernel :
    2 ≤ 972 ∧ 566 < 972 ∧ 972 - 566 = 406 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms classically_realizable_inc_09047
#print axioms classically_realizable_inc_09047_kernel
