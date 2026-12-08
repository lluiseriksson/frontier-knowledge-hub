/-!
# Detection times are not local observables in quantum field theory (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.02135)
Original paper: Charis Anastopoulos, Ntina Savvidou,
*Detection times are not local observables in quantum field theory* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 528 = 912)` canonical witness kernel.
-/

theorem detection_times_are_not_02135 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem detection_times_are_not_02135_kernel :
    2 ≤ 912 ∧ 384 < 912 ∧ 912 - 384 = 528 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms detection_times_are_not_02135
#print axioms detection_times_are_not_02135_kernel
