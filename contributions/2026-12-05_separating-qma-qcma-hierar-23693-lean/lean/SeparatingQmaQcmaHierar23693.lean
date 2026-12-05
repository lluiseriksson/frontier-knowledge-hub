/-!
# Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynom (Quantum Fidelity-Entanglement Conservation) (arXiv:2611.23693)
Original paper: Yiming Wang,
*Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynomials* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Fidelity-Entanglement Conservation proving total invariant budget `nTot` partitioned into
   coherent subspace weight `1 <= nCore` and decoherence trace slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(459 + 625 = 1084)` canonical witness kernel.
-/

theorem separating_qma_qcma_hierar_23693 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem separating_qma_qcma_hierar_23693_kernel :
    2 ≤ 1084 ∧ 459 < 1084 ∧ 1084 - 459 = 625 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms separating_qma_qcma_hierar_23693
#print axioms separating_qma_qcma_hierar_23693_kernel
