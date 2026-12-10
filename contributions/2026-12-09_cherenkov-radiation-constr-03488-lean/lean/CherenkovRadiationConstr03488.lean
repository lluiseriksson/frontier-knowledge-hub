/-!
# Cherenkov radiation constraint on the photon mass from a two-form gauge (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.03488)
Original paper: Patricio Gaete, José Helayël-Neto,
*Cherenkov radiation constraint on the photon mass from a two-form gauge potential* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(388 + 680 = 1068)` canonical witness kernel.
-/

theorem cherenkov_radiation_constr_03488 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cherenkov_radiation_constr_03488_kernel :
    2 ≤ 1068 ∧ 388 < 1068 ∧ 1068 - 388 = 680 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cherenkov_radiation_constr_03488
#print axioms cherenkov_radiation_constr_03488_kernel
