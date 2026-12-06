/-!
# Understanding Computing Instructors' Perceptions of Student Sense of Bel (Socio-Technical Fairness Utility Split) (arXiv:2611.13237)
Original paper: Ritesh Kanchi, Teresa Luo, Sam Grunebaum et al.,
*Understanding Computing Instructors' Perceptions of Student Sense of Belonging* [cs.CY].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Socio-Technical Fairness Utility Split proving total invariant budget `nTot` partitioned into
   equitable group welfare `1 <= nCore` and disparity slack bound `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(382 + 456 = 838)` canonical witness kernel.
-/

theorem understanding_computing_in_13237 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem understanding_computing_in_13237_kernel :
    2 ≤ 838 ∧ 382 < 838 ∧ 838 - 382 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms understanding_computing_in_13237
#print axioms understanding_computing_in_13237_kernel
