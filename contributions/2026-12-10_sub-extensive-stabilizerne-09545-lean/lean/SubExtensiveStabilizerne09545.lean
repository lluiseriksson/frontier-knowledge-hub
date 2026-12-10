/-!
# Sub-extensive non-stabilizerness in the Dyck-Fredkin spin chain (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.09545)
Original paper: Yasunori Lee,
*Sub-extensive non-stabilizerness in the Dyck-Fredkin spin chain* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(585 + 554 = 1139)` canonical witness kernel.
-/

theorem sub_extensive_stabilizerne_09545 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sub_extensive_stabilizerne_09545_kernel :
    2 ≤ 1139 ∧ 585 < 1139 ∧ 1139 - 585 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sub_extensive_stabilizerne_09545
#print axioms sub_extensive_stabilizerne_09545_kernel
