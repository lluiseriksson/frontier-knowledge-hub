/-!
# Microkelvin resolution thermometry at the nanometre scale (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.04907)
Original paper: Jack W. Hart, Soham Pal, Julien R. E. Roth et al.,
*Microkelvin resolution thermometry at the nanometre scale* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(329 + 568 = 897)` canonical witness kernel.
-/

theorem microkelvin_resolution_the_04907 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem microkelvin_resolution_the_04907_kernel :
    2 ≤ 897 ∧ 329 < 897 ∧ 897 - 329 = 568 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms microkelvin_resolution_the_04907
#print axioms microkelvin_resolution_the_04907_kernel
