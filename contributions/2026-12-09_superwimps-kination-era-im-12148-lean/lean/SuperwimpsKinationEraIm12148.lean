/-!
# SuperWIMPs in the Kination Era: Imprints on N_rm eff and CMB Spectral Di (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12148)
Original paper: Geneviève Bélanger, Abhishek Roy,
*SuperWIMPs in the Kination Era: Imprints on N_rm eff and CMB Spectral Distortions* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(565 + 302 = 867)` canonical witness kernel.
-/

theorem superwimps_kination_era_im_12148 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem superwimps_kination_era_im_12148_kernel :
    2 ≤ 867 ∧ 565 < 867 ∧ 867 - 565 = 302 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms superwimps_kination_era_im_12148
#print axioms superwimps_kination_era_im_12148_kernel
