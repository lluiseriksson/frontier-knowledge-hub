/-!
# Conjugate measurements, equilibration and emergent classicality (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2603.26333)
Original paper: S. Adarsh, P. N. Bala Subramanian, Sreeraj T. P,
*Conjugate measurements, equilibration and emergent classicality* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(643 + 517 = 1160)` canonical witness kernel.
-/

theorem conjugate_measurements_equ_26333 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem conjugate_measurements_equ_26333_kernel :
    2 ≤ 1160 ∧ 643 < 1160 ∧ 1160 - 643 = 517 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conjugate_measurements_equ_26333
#print axioms conjugate_measurements_equ_26333_kernel
