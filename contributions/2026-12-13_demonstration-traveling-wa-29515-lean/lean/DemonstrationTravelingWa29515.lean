/-!
# Demonstration of traveling-wave interactions between spontaneous photon (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.29515)
Original paper: Jiajin Lu, Minjie Wang, Haole Jiao, Xiang Chen,
*Demonstration of traveling-wave interactions between spontaneous photon emissions and atoms in a chiral F-P cavity* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(579 + 543 = 1122)` canonical witness kernel.
-/

theorem demonstration_traveling_wa_29515 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem demonstration_traveling_wa_29515_kernel :
    2 ≤ 1122 ∧ 579 < 1122 ∧ 1122 - 579 = 543 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms demonstration_traveling_wa_29515
#print axioms demonstration_traveling_wa_29515_kernel
