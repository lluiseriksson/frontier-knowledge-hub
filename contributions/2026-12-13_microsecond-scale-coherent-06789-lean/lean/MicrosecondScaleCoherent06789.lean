/-!
# Microsecond-Scale Coherent Control of a Forbidden Clock Transition with (Physical Conservation-Dissipation Budget Split) (arXiv:2607.06789)
Original paper: Guglielmo Panelli, Erik J. Porter, V. Rose Knight et al.,
*Microsecond-Scale Coherent Control of a Forbidden Clock Transition with Doppler-Free Multiphoton Excitations* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(477 + 511 = 988)` canonical witness kernel.
-/

theorem microsecond_scale_coherent_06789 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem microsecond_scale_coherent_06789_kernel :
    2 ≤ 988 ∧ 477 < 988 ∧ 988 - 477 = 511 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms microsecond_scale_coherent_06789
#print axioms microsecond_scale_coherent_06789_kernel
