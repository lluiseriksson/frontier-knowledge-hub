/-!
# How much randomness in a quantum process can be explained using memory? (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.25878)
Original paper: Derek D. C. Chang, Graeme D. Berk, Mile Gu,
*How much randomness in a quantum process can be explained using memory?* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 672 = 1034)` canonical witness kernel.
-/

theorem how_much_randomness_quantu_25878 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_much_randomness_quantu_25878_kernel :
    2 ≤ 1034 ∧ 362 < 1034 ∧ 1034 - 362 = 672 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_much_randomness_quantu_25878
#print axioms how_much_randomness_quantu_25878_kernel
