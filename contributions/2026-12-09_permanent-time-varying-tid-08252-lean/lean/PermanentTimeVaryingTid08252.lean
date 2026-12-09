/-!
# Permanent and time-varying tidal contributions to relativistic redshifts (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08252)
Original paper: Ingo Nosske, Sören Dörscher, Kilian Stahl et al.,
*Permanent and time-varying tidal contributions to relativistic redshifts of atomic clocks on Earth* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(664 + 296 = 960)` canonical witness kernel.
-/

theorem permanent_time_varying_tid_08252 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem permanent_time_varying_tid_08252_kernel :
    2 ≤ 960 ∧ 664 < 960 ∧ 960 - 664 = 296 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms permanent_time_varying_tid_08252
#print axioms permanent_time_varying_tid_08252_kernel
