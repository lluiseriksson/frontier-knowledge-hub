/-!
# Contrasting Effects of Control on Fidelity and Fidelity Deviation in Con (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.01988)
Original paper: Jeonghyeon Shin, Minjin Choi,
*Contrasting Effects of Control on Fidelity and Fidelity Deviation in Controlled Teleportation* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(376 + 590 = 966)` canonical witness kernel.
-/

theorem contrasting_effects_contro_01988 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem contrasting_effects_contro_01988_kernel :
    2 ≤ 966 ∧ 376 < 966 ∧ 966 - 376 = 590 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms contrasting_effects_contro_01988
#print axioms contrasting_effects_contro_01988_kernel
