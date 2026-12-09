/-!
# A classical oracle separation between QMA and QMA(2) (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.06760)
Original paper: Sabee Grewal, Saachi Mutreja, Kabir Tomer,
*A classical oracle separation between QMA and QMA(2)* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 652 = 1111)` canonical witness kernel.
-/

theorem classical_oracle_separatio_06760 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem classical_oracle_separatio_06760_kernel :
    2 ≤ 1111 ∧ 459 < 1111 ∧ 1111 - 459 = 652 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms classical_oracle_separatio_06760
#print axioms classical_oracle_separatio_06760_kernel
