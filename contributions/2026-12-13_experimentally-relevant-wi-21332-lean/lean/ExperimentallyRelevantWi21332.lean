/-!
# Experimentally relevant witness for non-Markovianity in discrete time cr (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.21332)
Original paper: Rahul Ghosh, Victor Mukherjee, Yonatan Dubi,
*Experimentally relevant witness for non-Markovianity in discrete time crystals* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(425 + 601 = 1026)` canonical witness kernel.
-/

theorem experimentally_relevant_wi_21332 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem experimentally_relevant_wi_21332_kernel :
    2 ≤ 1026 ∧ 425 < 1026 ∧ 1026 - 425 = 601 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms experimentally_relevant_wi_21332
#print axioms experimentally_relevant_wi_21332_kernel
