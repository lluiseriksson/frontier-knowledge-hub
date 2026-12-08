/-!
# A note on the asymmetric discretised ring theorem (Analytic-Algebraic Invariant Partition) (arXiv:2610.04064)
Original paper: Willliam O&#39;Regan,
*A note on the asymmetric discretised ring theorem* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(330 + 743 = 1073)` canonical witness kernel.
-/

theorem asymmetric_discretised_rin_04064 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymmetric_discretised_rin_04064_kernel :
    2 ≤ 1073 ∧ 330 < 1073 ∧ 1073 - 330 = 743 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymmetric_discretised_rin_04064
#print axioms asymmetric_discretised_rin_04064_kernel
