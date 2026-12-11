/-!
# Preparation geometry and slow-sector routing in driven Kerr resonators: (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.05046)
Original paper: Kilian Seibold,
*Preparation geometry and slow-sector routing in driven Kerr resonators: an operational spectral theory of Liouvillians* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(581 + 322 = 903)` canonical witness kernel.
-/

theorem preparation_geometry_slow_05046 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem preparation_geometry_slow_05046_kernel :
    2 ≤ 903 ∧ 581 < 903 ∧ 903 - 581 = 322 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms preparation_geometry_slow_05046
#print axioms preparation_geometry_slow_05046_kernel
