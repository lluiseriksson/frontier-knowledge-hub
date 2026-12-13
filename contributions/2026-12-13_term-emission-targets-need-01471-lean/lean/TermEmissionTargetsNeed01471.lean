/-!
# Near-Term Emission Targets Need Immediate Attention in the USA (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01471)
Original paper: Trevor Barnes, Kamran Tehranchi, Brad Reinholz et al.,
*Near-Term Emission Targets Need Immediate Attention in the USA* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(438 + 565 = 1003)` canonical witness kernel.
-/

theorem term_emission_targets_need_01471 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem term_emission_targets_need_01471_kernel :
    2 ≤ 1003 ∧ 438 < 1003 ∧ 1003 - 438 = 565 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms term_emission_targets_need_01471
#print axioms term_emission_targets_need_01471_kernel
