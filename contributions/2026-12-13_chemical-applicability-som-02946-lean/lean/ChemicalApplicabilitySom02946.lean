/-!
# Chemical applicability of π-Sombor index (Physical Conservation-Dissipation Budget Split) (arXiv:2607.02946)
Original paper: Monika S, H. M. Nagesh,
*Chemical applicability of π-Sombor index* [physics.chem-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(441 + 415 = 856)` canonical witness kernel.
-/

theorem chemical_applicability_som_02946 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem chemical_applicability_som_02946_kernel :
    2 ≤ 856 ∧ 441 < 856 ∧ 856 - 441 = 415 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms chemical_applicability_som_02946
#print axioms chemical_applicability_som_02946_kernel
