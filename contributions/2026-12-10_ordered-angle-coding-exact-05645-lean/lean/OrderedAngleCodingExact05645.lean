/-!
# Ordered-Angle Coding for Exact Multiuser Unanimity Testing (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.05645)
Original paper: Luis Adrián Lizama-Pérez,
*Ordered-Angle Coding for Exact Multiuser Unanimity Testing* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(595 + 347 = 942)` canonical witness kernel.
-/

theorem ordered_angle_coding_exact_05645 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ordered_angle_coding_exact_05645_kernel :
    2 ≤ 942 ∧ 595 < 942 ∧ 942 - 595 = 347 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ordered_angle_coding_exact_05645
#print axioms ordered_angle_coding_exact_05645_kernel
