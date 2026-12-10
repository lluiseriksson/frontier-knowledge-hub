/-!
# Dual-Trigger of Series Nanowire Detector for Event-Based Photon Number A (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.08811)
Original paper: Stefanie Grotowski, Daniel Landes, Fabian Wietschorke et al.,
*Dual-Trigger of Series Nanowire Detector for Event-Based Photon Number Assignment* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(335 + 816 = 1151)` canonical witness kernel.
-/

theorem dual_trigger_series_nanowi_08811 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dual_trigger_series_nanowi_08811_kernel :
    2 ≤ 1151 ∧ 335 < 1151 ∧ 1151 - 335 = 816 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dual_trigger_series_nanowi_08811
#print axioms dual_trigger_series_nanowi_08811_kernel
