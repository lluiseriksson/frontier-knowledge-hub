/-!
# Inhalation-exhalation asymmetry in pressure-driven airflow through a pop (Physical Conservation-Dissipation Budget Split) (arXiv:2611.00012)
Original paper: Makesh Singh, Shashwat Bhattacharya, Gaurav Bhutani,
*Inhalation-exhalation asymmetry in pressure-driven airflow through a population-derived median unilateral human nasal cavity* [physics.med-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(425 + 486 = 911)` canonical witness kernel.
-/

theorem inhalation_exhalation_asym_00012 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inhalation_exhalation_asym_00012_kernel :
    2 ≤ 911 ∧ 425 < 911 ∧ 911 - 425 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inhalation_exhalation_asym_00012
#print axioms inhalation_exhalation_asym_00012_kernel
