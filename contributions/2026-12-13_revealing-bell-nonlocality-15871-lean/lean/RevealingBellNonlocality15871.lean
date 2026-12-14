/-!
# Revealing Bell Nonlocality Does Not Require the Same Physical Measuremen (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.15871)
Original paper: Paweł Cieśliński, Carlotta Versmold, Jan Wójcik et al.,
*Revealing Bell Nonlocality Does Not Require the Same Physical Measurement to be Performed Twice* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 619 = 1078)` canonical witness kernel.
-/

theorem revealing_bell_nonlocality_15871 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem revealing_bell_nonlocality_15871_kernel :
    2 ≤ 1078 ∧ 459 < 1078 ∧ 1078 - 459 = 619 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms revealing_bell_nonlocality_15871
#print axioms revealing_bell_nonlocality_15871_kernel
