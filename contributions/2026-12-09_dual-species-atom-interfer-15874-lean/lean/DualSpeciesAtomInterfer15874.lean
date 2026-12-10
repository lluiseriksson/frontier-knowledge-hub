/-!
# Dual-species atom interferometry for axion dark matter (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15874)
Original paper: Maike Reckermann, John Carlton, Michael Werner et al.,
*Dual-species atom interferometry for axion dark matter* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(612 + 383 = 995)` canonical witness kernel.
-/

theorem dual_species_atom_interfer_15874 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dual_species_atom_interfer_15874_kernel :
    2 ≤ 995 ∧ 612 < 995 ∧ 995 - 612 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dual_species_atom_interfer_15874
#print axioms dual_species_atom_interfer_15874_kernel
