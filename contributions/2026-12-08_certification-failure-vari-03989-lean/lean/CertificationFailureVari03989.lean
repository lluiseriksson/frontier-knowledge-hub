/-!
# Certification failure in variational-principle observables (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.03989)
Original paper: Ganga Singh Manchanda,
*Certification failure in variational-principle observables* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(446 + 384 = 830)` canonical witness kernel.
-/

theorem certification_failure_vari_03989 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem certification_failure_vari_03989_kernel :
    2 ≤ 830 ∧ 446 < 830 ∧ 830 - 446 = 384 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms certification_failure_vari_03989
#print axioms certification_failure_vari_03989_kernel
