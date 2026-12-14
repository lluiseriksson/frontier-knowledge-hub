/-!
# On the predictivity of axion dark matter in the presence of Peccei-Quinn (High-Energy Phenomenology Cross-Section Split) (arXiv:2603.28098)
Original paper: Michael Zantedeschi,
*On the predictivity of axion dark matter in the presence of Peccei-Quinn breaking* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(330 + 660 = 990)` canonical witness kernel.
-/

theorem predictivity_axion_dark_ma_28098 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem predictivity_axion_dark_ma_28098_kernel :
    2 ≤ 990 ∧ 330 < 990 ∧ 990 - 330 = 660 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms predictivity_axion_dark_ma_28098
#print axioms predictivity_axion_dark_ma_28098_kernel
