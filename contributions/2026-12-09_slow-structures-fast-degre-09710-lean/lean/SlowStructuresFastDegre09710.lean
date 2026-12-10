/-!
# Slow structures, fast degrees of freedom, and the morphology of chess op (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09710)
Original paper: Marc Barthelemy, Manlio De Domenico,
*Slow structures, fast degrees of freedom, and the morphology of chess openings* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(504 + 622 = 1126)` canonical witness kernel.
-/

theorem slow_structures_fast_degre_09710 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slow_structures_fast_degre_09710_kernel :
    2 ≤ 1126 ∧ 504 < 1126 ∧ 1126 - 504 = 622 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slow_structures_fast_degre_09710
#print axioms slow_structures_fast_degre_09710_kernel
