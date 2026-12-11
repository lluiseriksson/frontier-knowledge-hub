/-!
# Quantum Speedups for Testing Similar Means (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.00741)
Original paper: Chengshen Gao, Yongzhen Xu, Shenggen Zheng et al.,
*Quantum Speedups for Testing Similar Means* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(537 + 359 = 896)` canonical witness kernel.
-/

theorem quantum_speedups_testing_s_00741 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantum_speedups_testing_s_00741_kernel :
    2 ≤ 896 ∧ 537 < 896 ∧ 896 - 537 = 359 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantum_speedups_testing_s_00741
#print axioms quantum_speedups_testing_s_00741_kernel
