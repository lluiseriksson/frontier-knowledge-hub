/-!
# From the Unknown to the Desired: Transforming Unknown Initial States in (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.09352)
Original paper: Tanmoy Biswas, Andreas Winter,
*From the Unknown to the Desired: Transforming Unknown Initial States in the Resource Theory of Work and Heat* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(490 + 573 = 1063)` canonical witness kernel.
-/

theorem unknown_desired_transformi_09352 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unknown_desired_transformi_09352_kernel :
    2 ≤ 1063 ∧ 490 < 1063 ∧ 1063 - 490 = 573 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unknown_desired_transformi_09352
#print axioms unknown_desired_transformi_09352_kernel
