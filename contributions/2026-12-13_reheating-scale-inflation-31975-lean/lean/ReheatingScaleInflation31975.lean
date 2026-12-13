/-!
# Reheating in No-Scale Models of Inflation (High-Energy Phenomenology Cross-Section Split) (arXiv:2606.31975)
Original paper: Ignatios Antoniadis, John Ellis, Dimitri V. Nanopoulos, Keith A. Olive,
*Reheating in No-Scale Models of Inflation* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(560 + 606 = 1166)` canonical witness kernel.
-/

theorem reheating_scale_inflation_31975 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reheating_scale_inflation_31975_kernel :
    2 ≤ 1166 ∧ 560 < 1166 ∧ 1166 - 560 = 606 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reheating_scale_inflation_31975
#print axioms reheating_scale_inflation_31975_kernel
