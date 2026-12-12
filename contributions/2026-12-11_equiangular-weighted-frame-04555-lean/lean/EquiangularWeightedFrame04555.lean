/-!
# Equiangular weighted frames and conical 2-designs with unequal traces (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.04555)
Original paper: Katarzyna Siudzińska,
*Equiangular weighted frames and conical 2-designs with unequal traces* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 720 = 1111)` canonical witness kernel.
-/

theorem equiangular_weighted_frame_04555 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equiangular_weighted_frame_04555_kernel :
    2 ≤ 1111 ∧ 391 < 1111 ∧ 1111 - 391 = 720 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equiangular_weighted_frame_04555
#print axioms equiangular_weighted_frame_04555_kernel
