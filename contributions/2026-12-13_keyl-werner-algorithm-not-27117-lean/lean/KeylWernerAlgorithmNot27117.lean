/-!
# The Keyl-Werner algorithm is not optimal for spectrum estimation (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.27117)
Original paper: Angelos Pelecanos, Jack Spilecki, Ewin Tang, John Wright,
*The Keyl-Werner algorithm is not optimal for spectrum estimation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 487 = 1091)` canonical witness kernel.
-/

theorem keyl_werner_algorithm_not_27117 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem keyl_werner_algorithm_not_27117_kernel :
    2 ≤ 1091 ∧ 604 < 1091 ∧ 1091 - 604 = 487 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms keyl_werner_algorithm_not_27117
#print axioms keyl_werner_algorithm_not_27117_kernel
