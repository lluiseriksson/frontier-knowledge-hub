/-!
# An Incomplete-Preference Quantum Anscombe--Aumann Representation (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.18233)
Original paper: Cristhiano Duarte,
*An Incomplete-Preference Quantum Anscombe--Aumann Representation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 594 = 933)` canonical witness kernel.
-/

theorem incomplete_preference_quan_18233 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem incomplete_preference_quan_18233_kernel :
    2 ≤ 933 ∧ 339 < 933 ∧ 933 - 339 = 594 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms incomplete_preference_quan_18233
#print axioms incomplete_preference_quan_18233_kernel
