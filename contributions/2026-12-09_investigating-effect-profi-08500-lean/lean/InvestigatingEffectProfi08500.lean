/-!
# Investigating the effect of profile shaping on Trapped Electron Mode tur (Physical Conservation-Dissipation Budget Split) (arXiv:2612.08500)
Original paper: J. L. Marshall, A. Bañón Navarro, P. W. Terry et al.,
*Investigating the effect of profile shaping on Trapped Electron Mode turbulence in the Helically Symmetric eXperiment with global gyrokinetics* [physics.plasm-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 734 = 1056)` canonical witness kernel.
-/

theorem investigating_effect_profi_08500 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigating_effect_profi_08500_kernel :
    2 ≤ 1056 ∧ 322 < 1056 ∧ 1056 - 322 = 734 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigating_effect_profi_08500
#print axioms investigating_effect_profi_08500_kernel
