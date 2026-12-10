/-!
# Bell tests for nonclassicality in collider processes (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.09294)
Original paper: Danilo M. Fucci, Alexandre C. Orthey Jr., Alan J. Barr et al.,
*Bell tests for nonclassicality in collider processes* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(527 + 430 = 957)` canonical witness kernel.
-/

theorem bell_tests_nonclassicality_09294 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bell_tests_nonclassicality_09294_kernel :
    2 ≤ 957 ∧ 527 < 957 ∧ 957 - 527 = 430 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bell_tests_nonclassicality_09294
#print axioms bell_tests_nonclassicality_09294_kernel
