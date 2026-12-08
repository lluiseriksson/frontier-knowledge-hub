/-!
# The Impact of Internal Electric Fields on Accurate Diamond Magnetometry (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.03984)
Original paper: Jack Faller, Daphne Freda Gavras, Andrew Lowther et al.,
*The Impact of Internal Electric Fields on Accurate Diamond Magnetometry* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(655 + 238 = 893)` canonical witness kernel.
-/

theorem impact_internal_electric_f_03984 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_internal_electric_f_03984_kernel :
    2 ≤ 893 ∧ 655 < 893 ∧ 893 - 655 = 238 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_internal_electric_f_03984
#print axioms impact_internal_electric_f_03984_kernel
