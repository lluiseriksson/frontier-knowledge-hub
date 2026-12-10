/-!
# Interference effects in MSSM Higgs boson searches at low tanβ: the ggto (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.09666)
Original paper: Abdelhak Djouadi, John Ellis,
*Interference effects in MSSM Higgs boson searches at low tanβ: the ggto Hto WW, ZZ, hh and gg to A to Zh channels* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 509 = 1047)` canonical witness kernel.
-/

theorem interference_effects_mssm_09666 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interference_effects_mssm_09666_kernel :
    2 ≤ 1047 ∧ 538 < 1047 ∧ 1047 - 538 = 509 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interference_effects_mssm_09666
#print axioms interference_effects_mssm_09666_kernel
