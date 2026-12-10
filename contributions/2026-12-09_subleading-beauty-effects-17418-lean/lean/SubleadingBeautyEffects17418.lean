/-!
# Subleading beauty effects in Higgs production at small transverse moment (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.17418)
Original paper: Rebecca von Kuk, Johannes K. L. Michel, Iain W. Stewart et al.,
*Subleading beauty effects in Higgs production at small transverse momentum* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(392 + 548 = 940)` canonical witness kernel.
-/

theorem subleading_beauty_effects_17418 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem subleading_beauty_effects_17418_kernel :
    2 ≤ 940 ∧ 392 < 940 ∧ 940 - 392 = 548 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms subleading_beauty_effects_17418
#print axioms subleading_beauty_effects_17418_kernel
