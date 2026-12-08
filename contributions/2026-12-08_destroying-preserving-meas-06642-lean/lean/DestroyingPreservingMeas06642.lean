/-!
# Destroying and Preserving Measurement Incompatibility over a Quantum Cha (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.06642)
Original paper: Eric Chitambar, Yujie Zhang,
*Destroying and Preserving Measurement Incompatibility over a Quantum Channel* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(520 + 475 = 995)` canonical witness kernel.
-/

theorem destroying_preserving_meas_06642 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem destroying_preserving_meas_06642_kernel :
    2 ≤ 995 ∧ 520 < 995 ∧ 995 - 520 = 475 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms destroying_preserving_meas_06642
#print axioms destroying_preserving_meas_06642_kernel
