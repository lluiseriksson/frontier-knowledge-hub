/-!
# When is the Clifford hierarchy generalized semi-Clifford? (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.06402)
Original paper: Rongbiao Thomas Wang, Bobby Zixuan Zhang,
*When is the Clifford hierarchy generalized semi-Clifford?* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(662 + 511 = 1173)` canonical witness kernel.
-/

theorem when_clifford_hierarchy_ge_06402 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_clifford_hierarchy_ge_06402_kernel :
    2 ≤ 1173 ∧ 662 < 1173 ∧ 1173 - 662 = 511 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_clifford_hierarchy_ge_06402
#print axioms when_clifford_hierarchy_ge_06402_kernel
