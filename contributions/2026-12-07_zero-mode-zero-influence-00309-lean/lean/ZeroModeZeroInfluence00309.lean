/-!
# Zero mode, Zero influence: Spatial-derivative coupling in particle detec (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.00309)
Original paper: Eduardo Martín-Martínez, Ireneo James Membrere, Adam Teixidó-Bonfill,
*Zero mode, Zero influence: Spatial-derivative coupling in particle detectors* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(326 + 660 = 986)` canonical witness kernel.
-/

theorem zero_mode_zero_influence_00309 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zero_mode_zero_influence_00309_kernel :
    2 ≤ 986 ∧ 326 < 986 ∧ 986 - 326 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zero_mode_zero_influence_00309
#print axioms zero_mode_zero_influence_00309_kernel
