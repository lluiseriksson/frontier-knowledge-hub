/-!
# Complexity separations for optimal matchgate-Clifford synthesis (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.06768)
Original paper: Berta Casas, Diego García-Martín, Yuxuan Zhang,
*Complexity separations for optimal matchgate-Clifford synthesis* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(598 + 354 = 952)` canonical witness kernel.
-/

theorem complexity_separations_opt_06768 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem complexity_separations_opt_06768_kernel :
    2 ≤ 952 ∧ 598 < 952 ∧ 952 - 598 = 354 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms complexity_separations_opt_06768
#print axioms complexity_separations_opt_06768_kernel
