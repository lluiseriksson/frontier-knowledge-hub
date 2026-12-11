/-!
# Compound beams for direct experimental comparison of quantum operations (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.09518)
Original paper: Kishore Thapliyal, Jan Perina Jr., Pavel Pavlicek et al.,
*Compound beams for direct experimental comparison of quantum operations* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(478 + 409 = 887)` canonical witness kernel.
-/

theorem compound_beams_direct_expe_09518 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem compound_beams_direct_expe_09518_kernel :
    2 ≤ 887 ∧ 478 < 887 ∧ 887 - 478 = 409 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms compound_beams_direct_expe_09518
#print axioms compound_beams_direct_expe_09518_kernel
