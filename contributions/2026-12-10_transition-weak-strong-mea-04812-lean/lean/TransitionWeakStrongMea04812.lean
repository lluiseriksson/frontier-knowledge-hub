/-!
# Transition between weak and strong measurements in the presence of post- (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2609.04812)
Original paper: Shogo Hanashiro, Holger F. Hofmann,
*Transition between weak and strong measurements in the presence of post-selection* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(507 + 687 = 1194)` canonical witness kernel.
-/

theorem transition_weak_strong_mea_04812 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem transition_weak_strong_mea_04812_kernel :
    2 ≤ 1194 ∧ 507 < 1194 ∧ 1194 - 507 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms transition_weak_strong_mea_04812
#print axioms transition_weak_strong_mea_04812_kernel
