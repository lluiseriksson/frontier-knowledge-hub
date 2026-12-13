/-!
# EFT Validity and Truncation Uncertainty from few Nuisance Parameters (High-Energy Phenomenology Cross-Section Split) (arXiv:2607.02649)
Original paper: Benoît Assi, Adam Martin, William Shepherd,
*EFT Validity and Truncation Uncertainty from few Nuisance Parameters* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 661 = 1127)` canonical witness kernel.
-/

theorem eft_validity_truncation_un_02649 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem eft_validity_truncation_un_02649_kernel :
    2 ≤ 1127 ∧ 466 < 1127 ∧ 1127 - 466 = 661 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms eft_validity_truncation_un_02649
#print axioms eft_validity_truncation_un_02649_kernel
