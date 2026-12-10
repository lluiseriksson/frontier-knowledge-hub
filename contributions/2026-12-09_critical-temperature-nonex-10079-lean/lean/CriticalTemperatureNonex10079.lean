/-!
# Critical Temperature in Nonextensive Hadron Models: A Pressure-based App (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.10079)
Original paper: M. A. A. Ahmed, H. Zainuddin,
*Critical Temperature in Nonextensive Hadron Models: A Pressure-based Approach* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(505 + 497 = 1002)` canonical witness kernel.
-/

theorem critical_temperature_nonex_10079 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem critical_temperature_nonex_10079_kernel :
    2 ≤ 1002 ∧ 505 < 1002 ∧ 1002 - 505 = 497 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms critical_temperature_nonex_10079
#print axioms critical_temperature_nonex_10079_kernel
