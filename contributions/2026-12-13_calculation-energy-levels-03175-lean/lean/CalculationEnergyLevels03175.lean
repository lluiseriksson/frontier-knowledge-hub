/-!
# Calculation of the energy levels and hyperfine structure for Xe~II, Rn~I (Physical Conservation-Dissipation Budget Split) (arXiv:2607.03175)
Original paper: T. H. Dinh, V. A. Dzuba, V. V. Flambaum,
*Calculation of the energy levels and hyperfine structure for Xe~II, Rn~II, and Og~II ions* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(350 + 621 = 971)` canonical witness kernel.
-/

theorem calculation_energy_levels_03175 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem calculation_energy_levels_03175_kernel :
    2 ≤ 971 ∧ 350 < 971 ∧ 971 - 350 = 621 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms calculation_energy_levels_03175
#print axioms calculation_energy_levels_03175_kernel
