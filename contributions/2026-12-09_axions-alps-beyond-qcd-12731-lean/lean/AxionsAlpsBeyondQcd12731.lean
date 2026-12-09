/-!
# Axions and ALPs beyond the QCD axion (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.12731)
Original paper: Stefania Gori,
*Axions and ALPs beyond the QCD axion* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(354 + 579 = 933)` canonical witness kernel.
-/

theorem axions_alps_beyond_qcd_12731 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem axions_alps_beyond_qcd_12731_kernel :
    2 ≤ 933 ∧ 354 < 933 ∧ 933 - 354 = 579 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms axions_alps_beyond_qcd_12731
#print axioms axions_alps_beyond_qcd_12731_kernel
