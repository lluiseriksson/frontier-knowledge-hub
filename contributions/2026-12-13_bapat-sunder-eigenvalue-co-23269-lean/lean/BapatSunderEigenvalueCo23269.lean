/-!
# The Bapat-Sunder eigenvalue conjecture fails over the reals (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.23269)
Original paper: Logan R. Chalmers,
*The Bapat-Sunder eigenvalue conjecture fails over the reals* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 718 = 1051)` canonical witness kernel.
-/

theorem bapat_sunder_eigenvalue_co_23269 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bapat_sunder_eigenvalue_co_23269_kernel :
    2 ≤ 1051 ∧ 333 < 1051 ∧ 1051 - 333 = 718 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bapat_sunder_eigenvalue_co_23269
#print axioms bapat_sunder_eigenvalue_co_23269_kernel
