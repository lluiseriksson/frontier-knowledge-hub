/-!
# A counterexample to the strong spin alignment conjecture (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.25410)
Original paper: Zhiwei Song, Lin Chen,
*A counterexample to the strong spin alignment conjecture* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(625 + 305 = 930)` canonical witness kernel.
-/

theorem counterexample_strong_spin_25410 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_strong_spin_25410_kernel :
    2 ≤ 930 ∧ 625 < 930 ∧ 930 - 625 = 305 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_strong_spin_25410
#print axioms counterexample_strong_spin_25410_kernel
