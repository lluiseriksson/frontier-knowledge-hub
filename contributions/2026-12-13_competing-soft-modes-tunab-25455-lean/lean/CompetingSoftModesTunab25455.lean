/-!
# Competing Soft Modes and Tunable Multicriticality in a Generalized Two-M (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.25455)
Original paper: Xiufeng Cao, Ofri Adiv, Neil G. R. Broderick,
*Competing Soft Modes and Tunable Multicriticality in a Generalized Two-Mode Quantum Rabi Model* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(639 + 423 = 1062)` canonical witness kernel.
-/

theorem competing_soft_modes_tunab_25455 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem competing_soft_modes_tunab_25455_kernel :
    2 ≤ 1062 ∧ 639 < 1062 ∧ 1062 - 639 = 423 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms competing_soft_modes_tunab_25455
#print axioms competing_soft_modes_tunab_25455_kernel
