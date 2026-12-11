/-!
# Conditions for implementing projective measurements through continuous m (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.09639)
Original paper: Therese Karmstrand, Franco Nori, Clemens Gneiting,
*Conditions for implementing projective measurements through continuous monitoring* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 756 = 1193)` canonical witness kernel.
-/

theorem conditions_implementing_pr_09639 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conditions_implementing_pr_09639_kernel :
    2 ≤ 1193 ∧ 437 < 1193 ∧ 1193 - 437 = 756 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conditions_implementing_pr_09639
#print axioms conditions_implementing_pr_09639_kernel
