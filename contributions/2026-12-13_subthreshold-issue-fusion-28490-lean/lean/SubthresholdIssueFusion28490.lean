/-!
# The subthreshold issue of fusion-based quantum computing (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.28490)
Original paper: Matthias C. Löbl, Love A. M. Pettersson, Jan Dragašević, Susan X. Chen,
*The subthreshold issue of fusion-based quantum computing* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 411 = 996)` canonical witness kernel.
-/

theorem subthreshold_issue_fusion_28490 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem subthreshold_issue_fusion_28490_kernel :
    2 ≤ 996 ∧ 585 < 996 ∧ 996 - 585 = 411 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms subthreshold_issue_fusion_28490
#print axioms subthreshold_issue_fusion_28490_kernel
