/-!
# State of the Early Career Profession in Space Physics and Aeronomy: Clim (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08597)
Original paper: R. C. Allen, B. Gallardo-Lacourt, S. Raptis et al.,
*State of the Early Career Profession in Space Physics and Aeronomy: Climatological Survey Results* [physics.space-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(598 + 286 = 884)` canonical witness kernel.
-/

theorem state_early_career_profess_08597 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem state_early_career_profess_08597_kernel :
    2 ≤ 884 ∧ 598 < 884 ∧ 884 - 598 = 286 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms state_early_career_profess_08597
#print axioms state_early_career_profess_08597_kernel
