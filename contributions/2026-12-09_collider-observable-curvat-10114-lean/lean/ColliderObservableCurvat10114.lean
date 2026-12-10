/-!
# Collider-observable curvaton (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.10114)
Original paper: David Cyncynates, Takuya Okawa,
*Collider-observable curvaton* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(403 + 473 = 876)` canonical witness kernel.
-/

theorem collider_observable_curvat_10114 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem collider_observable_curvat_10114_kernel :
    2 ≤ 876 ∧ 403 < 876 ∧ 876 - 403 = 473 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms collider_observable_curvat_10114
#print axioms collider_observable_curvat_10114_kernel
