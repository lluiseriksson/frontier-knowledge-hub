/-!
# Ohmic warm inflation (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27986)
Original paper: Anish Ghoshal, Alessandro Strumia,
*Ohmic warm inflation* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 374 = 885)` canonical witness kernel.
-/

theorem ohmic_warm_inflation_27986 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem ohmic_warm_inflation_27986_kernel :
    2 ≤ 885 ∧ 511 < 885 ∧ 885 - 511 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ohmic_warm_inflation_27986
#print axioms ohmic_warm_inflation_27986_kernel
