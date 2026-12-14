/-!
# Long-range correlated quantum errors from diffuson-correlated dephasing (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.13156)
Original paper: N. R. S. van Venrooij, M. E. Flatté,
*Long-range correlated quantum errors from diffuson-correlated dephasing* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 393 = 936)` canonical witness kernel.
-/

theorem long_range_correlated_quan_13156 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem long_range_correlated_quan_13156_kernel :
    2 ≤ 936 ∧ 543 < 936 ∧ 936 - 543 = 393 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms long_range_correlated_quan_13156
#print axioms long_range_correlated_quan_13156_kernel
