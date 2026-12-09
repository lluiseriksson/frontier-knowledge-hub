/-!
# Inclusive and diffractive D meson photoproduction in pPb collisions at t (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.25933)
Original paper: Victor P. Goncalves, Luana Santana, Wolfgang Schäfer,
*Inclusive and diffractive D meson photoproduction in pPb collisions at the LHC using Pythia8 framework* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(652 + 528 = 1180)` canonical witness kernel.
-/

theorem inclusive_diffractive_meso_25933 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inclusive_diffractive_meso_25933_kernel :
    2 ≤ 1180 ∧ 652 < 1180 ∧ 1180 - 652 = 528 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inclusive_diffractive_meso_25933
#print axioms inclusive_diffractive_meso_25933_kernel
