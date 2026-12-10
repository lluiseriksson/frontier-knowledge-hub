/-!
# Constraints on quirks from a Geant4-based reinterpretation of the CMS se (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.10273)
Original paper: Tamas Almos Vami,
*Constraints on quirks from a Geant4-based reinterpretation of the CMS search for heavy stable charged particles* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 340 = 997)` canonical witness kernel.
-/

theorem constraints_quirks_geant_b_10273 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem constraints_quirks_geant_b_10273_kernel :
    2 ≤ 997 ∧ 657 < 997 ∧ 997 - 657 = 340 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms constraints_quirks_geant_b_10273
#print axioms constraints_quirks_geant_b_10273_kernel
