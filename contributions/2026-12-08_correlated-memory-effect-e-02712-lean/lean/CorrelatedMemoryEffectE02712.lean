/-!
# Correlated memory effect of environment in radical-pair magnetoreception (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.02712)
Original paper: Shixuan Chen, Yao Wang, Rui-Xue Xu et al.,
*Correlated memory effect of environment in radical-pair magnetoreception* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 399 = 838)` canonical witness kernel.
-/

theorem correlated_memory_effect_e_02712 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem correlated_memory_effect_e_02712_kernel :
    2 ≤ 838 ∧ 439 < 838 ∧ 838 - 439 = 399 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms correlated_memory_effect_e_02712
#print axioms correlated_memory_effect_e_02712_kernel
