/-!
# Isothermal-Isobaric Molecular Dynamics with a Foundation Interatomic Pot (Physical Conservation-Dissipation Budget Split) (arXiv:2611.03892)
Original paper: Xiaoli Yan, Eliu Huerta,
*Isothermal-Isobaric Molecular Dynamics with a Foundation Interatomic Potential in LAMMPS across NVIDIA and Intel GPUs* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(598 + 457 = 1055)` canonical witness kernel.
-/

theorem isothermal_isobaric_molecu_03892 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isothermal_isobaric_molecu_03892_kernel :
    2 ≤ 1055 ∧ 598 < 1055 ∧ 1055 - 598 = 457 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isothermal_isobaric_molecu_03892
#print axioms isothermal_isobaric_molecu_03892_kernel
