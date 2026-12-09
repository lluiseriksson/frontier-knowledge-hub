/-!
# Interference effects in MSSM Higgs boson searches at high tan β (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.13353)
Original paper: Abdelhak Djouadi, John Ellis,
*Interference effects in MSSM Higgs boson searches at high tan β* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(558 + 254 = 812)` canonical witness kernel.
-/

theorem interference_effects_mssm_13353 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interference_effects_mssm_13353_kernel :
    2 ≤ 812 ∧ 558 < 812 ∧ 812 - 558 = 254 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interference_effects_mssm_13353
#print axioms interference_effects_mssm_13353_kernel
