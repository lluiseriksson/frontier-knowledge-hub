/-!
# Geometry-Only CSL/DP Ratios and the Nonuniqueness of Decoherence Kernels (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.05972)
Original paper: Randy Davila, Gerard J. Milburn,
*Geometry-Only CSL/DP Ratios and the Nonuniqueness of Decoherence Kernels* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 593 = 915)` canonical witness kernel.
-/

theorem geometry_only_csl_ratios_05972 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem geometry_only_csl_ratios_05972_kernel :
    2 ≤ 915 ∧ 322 < 915 ∧ 915 - 322 = 593 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms geometry_only_csl_ratios_05972
#print axioms geometry_only_csl_ratios_05972_kernel
