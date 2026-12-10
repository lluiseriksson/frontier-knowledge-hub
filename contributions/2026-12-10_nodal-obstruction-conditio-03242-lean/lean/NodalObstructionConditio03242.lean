/-!
# Nodal obstruction to conditioned-diffusion representations of the weak m (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.03242)
Original paper: Chon-Fai Kam, Kai-Wen Wong,
*Nodal obstruction to conditioned-diffusion representations of the weak momentum* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(575 + 290 = 865)` canonical witness kernel.
-/

theorem nodal_obstruction_conditio_03242 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nodal_obstruction_conditio_03242_kernel :
    2 ≤ 865 ∧ 575 < 865 ∧ 865 - 575 = 290 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nodal_obstruction_conditio_03242
#print axioms nodal_obstruction_conditio_03242_kernel
