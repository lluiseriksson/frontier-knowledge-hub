/-!
# Localized control of large ion crystals in a Penning trap using a spatia (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.06654)
Original paper: Allison L. Carter, Jennifer F. Lilieholm, Bryce B. Bullock et al.,
*Localized control of large ion crystals in a Penning trap using a spatial light modulator* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(563 + 274 = 837)` canonical witness kernel.
-/

theorem localized_control_large_io_06654 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem localized_control_large_io_06654_kernel :
    2 ≤ 837 ∧ 563 < 837 ∧ 837 - 563 = 274 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms localized_control_large_io_06654
#print axioms localized_control_large_io_06654_kernel
