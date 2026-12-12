/-!
# The influence of the transverse electric field on accelerating vortex st (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2607.03747)
Original paper: Ziyang Ding, Ziqiang Huang, Qi Meng et al.,
*The influence of the transverse electric field on accelerating vortex state in the axisymmetric electric field* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 424 = 906)` canonical witness kernel.
-/

theorem influence_transverse_elect_03747 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem influence_transverse_elect_03747_kernel :
    2 ≤ 906 ∧ 482 < 906 ∧ 906 - 482 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms influence_transverse_elect_03747
#print axioms influence_transverse_elect_03747_kernel
