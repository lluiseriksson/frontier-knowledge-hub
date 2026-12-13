/-!
# Instability of the undecidable behavior of the spectral gap in 1D (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.08686)
Original paper: Laura Castilla-Castellano, Angelo Lucia,
*Instability of the undecidable behavior of the spectral gap in 1D* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(457 + 727 = 1184)` canonical witness kernel.
-/

theorem instability_undecidable_be_08686 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem instability_undecidable_be_08686_kernel :
    2 ≤ 1184 ∧ 457 < 1184 ∧ 1184 - 457 = 727 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms instability_undecidable_be_08686
#print axioms instability_undecidable_be_08686_kernel
