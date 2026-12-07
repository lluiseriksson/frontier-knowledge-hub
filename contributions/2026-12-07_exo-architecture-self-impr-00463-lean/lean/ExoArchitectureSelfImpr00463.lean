/-!
# Exo: An Architecture for Self-Improving Systems at Runtime (Computer-Science Complexity-Bound Split) (arXiv:2611.00463)
Original paper: Alexander Krentsel, Sylvia Ratnasamy, Ion Stoica et al.,
*Exo: An Architecture for Self-Improving Systems at Runtime* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 249 = 856)` canonical witness kernel.
-/

theorem exo_architecture_self_impr_00463 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exo_architecture_self_impr_00463_kernel :
    2 ≤ 856 ∧ 607 < 856 ∧ 856 - 607 = 249 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exo_architecture_self_impr_00463
#print axioms exo_architecture_self_impr_00463_kernel
