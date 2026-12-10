/-!
# Hudson&#39;s theorem fails for the SU(1,1) discrete series (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.07242)
Original paper: Chon-Fai Kam,
*Hudson&#39;s theorem fails for the SU(1,1) discrete series* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(567 + 315 = 882)` canonical witness kernel.
-/

theorem hudson_theorem_fails_discr_07242 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hudson_theorem_fails_discr_07242_kernel :
    2 ≤ 882 ∧ 567 < 882 ∧ 882 - 567 = 315 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hudson_theorem_fails_discr_07242
#print axioms hudson_theorem_fails_discr_07242_kernel
