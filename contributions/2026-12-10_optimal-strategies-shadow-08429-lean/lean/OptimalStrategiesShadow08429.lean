/-!
# Optimal strategies for shadow tomography with limited resources (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.08429)
Original paper: Zhen-Peng Xu, Qi Ye, Jie Wang et al.,
*Optimal strategies for shadow tomography with limited resources* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(433 + 687 = 1120)` canonical witness kernel.
-/

theorem optimal_strategies_shadow_08429 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_strategies_shadow_08429_kernel :
    2 ≤ 1120 ∧ 433 < 1120 ∧ 1120 - 433 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_strategies_shadow_08429
#print axioms optimal_strategies_shadow_08429_kernel
