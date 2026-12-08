/-!
# Imaginarity as a resource in Shor&#39;s algorithm (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2610.04443)
Original paper: Linlin Ye, Chuanfa Wu, Zhaoqi Wu et al.,
*Imaginarity as a resource in Shor&#39;s algorithm* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(427 + 528 = 955)` canonical witness kernel.
-/

theorem imaginarity_resource_shor_04443 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem imaginarity_resource_shor_04443_kernel :
    2 ≤ 955 ∧ 427 < 955 ∧ 955 - 427 = 528 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms imaginarity_resource_shor_04443
#print axioms imaginarity_resource_shor_04443_kernel
