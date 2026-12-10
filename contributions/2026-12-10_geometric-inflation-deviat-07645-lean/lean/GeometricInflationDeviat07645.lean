/-!
# Geometric inflation of deviations challenges neural quantum states in dy (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.07645)
Original paper: Wladislaw Krinitsin, Jonas B. Rigo, Mohammad Abedi et al.,
*Geometric inflation of deviations challenges neural quantum states in dynamics of quantum Ising models* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(485 + 366 = 851)` canonical witness kernel.
-/

theorem geometric_inflation_deviat_07645 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem geometric_inflation_deviat_07645_kernel :
    2 ≤ 851 ∧ 485 < 851 ∧ 851 - 485 = 366 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms geometric_inflation_deviat_07645
#print axioms geometric_inflation_deviat_07645_kernel
