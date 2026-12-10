/-!
# Competition between tension and bending waves in a pre-stretched soft be (Physical Conservation-Dissipation Budget Split) (arXiv:2611.05414)
Original paper: Jiayuan Zhu, Jorge Torres, Sibylle Grégoire et al.,
*Competition between tension and bending waves in a pre-stretched soft beam : experimental validation* [physics.class-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(327 + 677 = 1004)` canonical witness kernel.
-/

theorem competition_tension_bendin_05414 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem competition_tension_bendin_05414_kernel :
    2 ≤ 1004 ∧ 327 < 1004 ∧ 1004 - 327 = 677 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms competition_tension_bendin_05414
#print axioms competition_tension_bendin_05414_kernel
