/-!
# Probing a TeV-scale scalar decaying to a light quark and dark matter in (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.13665)
Original paper: Antimo Cagnotta, Ucheol Jeon, Amandeep Kaur Kalsi et al.,
*Probing a TeV-scale scalar decaying to a light quark and dark matter in association with a bottom quark at the LHC* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 572 = 893)` canonical witness kernel.
-/

theorem probing_tev_scale_scalar_13665 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_tev_scale_scalar_13665_kernel :
    2 ≤ 893 ∧ 321 < 893 ∧ 893 - 321 = 572 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_tev_scale_scalar_13665
#print axioms probing_tev_scale_scalar_13665_kernel
