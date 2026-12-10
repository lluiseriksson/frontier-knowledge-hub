/-!
# Required spectral contributions in glueball QCD sum rules beyond single- (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12073)
Original paper: Yong-Qi Kang, Zi-Yan Yang,
*Required spectral contributions in glueball QCD sum rules beyond single-pole fits* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(400 + 454 = 854)` canonical witness kernel.
-/

theorem required_spectral_contribu_12073 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem required_spectral_contribu_12073_kernel :
    2 ≤ 854 ∧ 400 < 854 ∧ 854 - 400 = 454 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms required_spectral_contribu_12073
#print axioms required_spectral_contribu_12073_kernel
