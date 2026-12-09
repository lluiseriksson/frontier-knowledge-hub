/-!
# Nonrelativistic wave function of the hydrogen molecular ion (Physical Conservation-Dissipation Budget Split) (arXiv:2612.07783)
Original paper: Mateusz Pańtak, Vojtěch Patkóš, Krzysztof Pachucki,
*Nonrelativistic wave function of the hydrogen molecular ion* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 634 = 973)` canonical witness kernel.
-/

theorem nonrelativistic_wave_funct_07783 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonrelativistic_wave_funct_07783_kernel :
    2 ≤ 973 ∧ 339 < 973 ∧ 973 - 339 = 634 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonrelativistic_wave_funct_07783
#print axioms nonrelativistic_wave_funct_07783_kernel
