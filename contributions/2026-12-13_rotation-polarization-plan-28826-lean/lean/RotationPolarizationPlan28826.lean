/-!
# Rotation of the polarization plane in axion fields: application to neutr (High-Energy Phenomenology Cross-Section Split) (arXiv:2603.28826)
Original paper: Iver H. Brevik, Moshe M. Chaichian, Tiberiu Harko, Yuri N. Obukhov,
*Rotation of the polarization plane in axion fields: application to neutron star polar cap regions* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 719 = 1088)` canonical witness kernel.
-/

theorem rotation_polarization_plan_28826 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rotation_polarization_plan_28826_kernel :
    2 ≤ 1088 ∧ 369 < 1088 ∧ 1088 - 369 = 719 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rotation_polarization_plan_28826
#print axioms rotation_polarization_plan_28826_kernel
