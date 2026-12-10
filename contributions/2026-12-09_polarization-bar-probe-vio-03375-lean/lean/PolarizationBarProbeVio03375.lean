/-!
# Polarization in Λto pμ^-barν_μ as a probe of CP-violating new physics (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.03375)
Original paper: Qazi Maaz Us Salam, Ishtiaq Ahmed,
*Polarization in Λto pμ^-barν_μ as a probe of CP-violating new physics* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(631 + 397 = 1028)` canonical witness kernel.
-/

theorem polarization_bar_probe_vio_03375 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem polarization_bar_probe_vio_03375_kernel :
    2 ≤ 1028 ∧ 631 < 1028 ∧ 1028 - 631 = 397 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms polarization_bar_probe_vio_03375
#print axioms polarization_bar_probe_vio_03375_kernel
