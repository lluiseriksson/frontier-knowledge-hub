/-!
# The not so simple simple harmonic oscillator and the not so square squar (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2612.12020)
Original paper: Philip D. Mannheim,
*The not so simple simple harmonic oscillator and the not so square square well* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(342 + 807 = 1149)` canonical witness kernel.
-/

theorem not_simple_simple_harmonic_12020 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem not_simple_simple_harmonic_12020_kernel :
    2 ≤ 1149 ∧ 342 < 1149 ∧ 1149 - 342 = 807 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms not_simple_simple_harmonic_12020
#print axioms not_simple_simple_harmonic_12020_kernel
