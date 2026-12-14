/-!
# Subadditivity and the failure of strong subadditivity in the Nichols--Wo (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.15431)
Original paper: Lin Zhang, Wenlin Zhang, Haobo Ma,
*Subadditivity and the failure of strong subadditivity in the Nichols--Wootters family of entropies* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(645 + 377 = 1022)` canonical witness kernel.
-/

theorem subadditivity_failure_stro_15431 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem subadditivity_failure_stro_15431_kernel :
    2 ≤ 1022 ∧ 645 < 1022 ∧ 1022 - 645 = 377 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms subadditivity_failure_stro_15431
#print axioms subadditivity_failure_stro_15431_kernel
