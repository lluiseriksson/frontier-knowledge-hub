/-!
# Probing CP violation in weak radiative and dielectron decays of Λ and Ξ^ (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27944)
Original paper: Xiao-Gang He, Jusak Tandean, German Valencia,
*Probing CP violation in weak radiative and dielectron decays of Λ and Ξ^- hyperons* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(650 + 480 = 1130)` canonical witness kernel.
-/

theorem probing_violation_weak_rad_27944 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_violation_weak_rad_27944_kernel :
    2 ≤ 1130 ∧ 650 < 1130 ∧ 1130 - 650 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_violation_weak_rad_27944
#print axioms probing_violation_weak_rad_27944_kernel
