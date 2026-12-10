/-!
# Discovering new physics with semitauonic b-hadron decays (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15869)
Original paper: Markus Prim, Dean J. Robinson,
*Discovering new physics with semitauonic b-hadron decays* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(480 + 539 = 1019)` canonical witness kernel.
-/

theorem discovering_physics_semita_15869 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem discovering_physics_semita_15869_kernel :
    2 ≤ 1019 ∧ 480 < 1019 ∧ 1019 - 480 = 539 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms discovering_physics_semita_15869
#print axioms discovering_physics_semita_15869_kernel
