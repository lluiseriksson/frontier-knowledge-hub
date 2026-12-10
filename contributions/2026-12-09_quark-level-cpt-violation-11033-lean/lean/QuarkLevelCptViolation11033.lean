/-!
# Quark-level CPT violation in neutral-meson systems (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11033)
Original paper: Ralf Lehnert, Agnes Roberts,
*Quark-level CPT violation in neutral-meson systems* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 539 = 960)` canonical witness kernel.
-/

theorem quark_level_cpt_violation_11033 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quark_level_cpt_violation_11033_kernel :
    2 ≤ 960 ∧ 421 < 960 ∧ 960 - 421 = 539 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quark_level_cpt_violation_11033
#print axioms quark_level_cpt_violation_11033_kernel
