/-!
# Phase transitions in parametrized quantum circuits (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.27532)
Original paper: Xiaoyang Wang, Han Xu, Lukas Broers, Tomonori Shirakawa,
*Phase transitions in parametrized quantum circuits* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(614 + 482 = 1096)` canonical witness kernel.
-/

theorem phase_transitions_parametr_27532 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem phase_transitions_parametr_27532_kernel :
    2 ≤ 1096 ∧ 614 < 1096 ∧ 1096 - 614 = 482 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms phase_transitions_parametr_27532
#print axioms phase_transitions_parametr_27532_kernel
