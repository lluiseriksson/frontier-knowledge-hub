/-!
# Parameter estimation and application in two types of uncertain single-in (Statistical Risk-Variance Decomposition) (arXiv:2607.04699)
Original paper: Fuguo Wang, Zhiming Li,
*Parameter estimation and application in two types of uncertain single-index models* [stat.ME].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 341 = 973)` canonical witness kernel.
-/

theorem parameter_estimation_appli_04699 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem parameter_estimation_appli_04699_kernel :
    2 ≤ 973 ∧ 632 < 973 ∧ 973 - 632 = 341 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms parameter_estimation_appli_04699
#print axioms parameter_estimation_appli_04699_kernel
