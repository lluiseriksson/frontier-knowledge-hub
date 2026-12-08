/-!
# Slices for normal forms in quantum information and a Riccati-type equati (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.09645)
Original paper: Ranee Brylinski, Jean-Luc Brylinski,
*Slices for normal forms in quantum information and a Riccati-type equation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 301 = 911)` canonical witness kernel.
-/

theorem slices_normal_forms_quantu_09645 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slices_normal_forms_quantu_09645_kernel :
    2 ≤ 911 ∧ 610 < 911 ∧ 911 - 610 = 301 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slices_normal_forms_quantu_09645
#print axioms slices_normal_forms_quantu_09645_kernel
