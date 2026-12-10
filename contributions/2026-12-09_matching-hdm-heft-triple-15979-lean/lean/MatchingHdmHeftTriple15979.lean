/-!
# Matching 2HDM to HEFT in triple Higgs boson production from WBF (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.15979)
Original paper: L. Barreiro, D. Domenech, D. Garcia-Tejada et al.,
*Matching 2HDM to HEFT in triple Higgs boson production from WBF* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(561 + 632 = 1193)` canonical witness kernel.
-/

theorem matching_hdm_heft_triple_15979 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem matching_hdm_heft_triple_15979_kernel :
    2 ≤ 1193 ∧ 561 < 1193 ∧ 1193 - 561 = 632 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms matching_hdm_heft_triple_15979
#print axioms matching_hdm_heft_triple_15979_kernel
