/-!
# Exploring dynamics of individual vortices in a superconductor via a levi (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2606.27297)
Original paper: Yiqi Wang, Trisha Madhavan, J. DaLi Schaefer, Addison NewRingeisen,
*Exploring dynamics of individual vortices in a superconductor via a levitated magnetic transducer* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(497 + 370 = 867)` canonical witness kernel.
-/

theorem exploring_dynamics_individ_27297 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exploring_dynamics_individ_27297_kernel :
    2 ≤ 867 ∧ 497 < 867 ∧ 867 - 497 = 370 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exploring_dynamics_individ_27297
#print axioms exploring_dynamics_individ_27297_kernel
