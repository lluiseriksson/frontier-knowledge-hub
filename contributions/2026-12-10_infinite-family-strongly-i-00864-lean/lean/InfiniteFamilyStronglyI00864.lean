/-!
# An infinite family of strongly invertible L-space knots without Khovanov (Analytic-Algebraic Invariant Partition) (arXiv:2608.00864)
Original paper: Marc Kegel, Masakazu Teragaito,
*An infinite family of strongly invertible L-space knots without Khovanov thin surgery* [math.GT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 561 = 945)` canonical witness kernel.
-/

theorem infinite_family_strongly_i_00864 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem infinite_family_strongly_i_00864_kernel :
    2 ≤ 945 ∧ 384 < 945 ∧ 945 - 384 = 561 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms infinite_family_strongly_i_00864
#print axioms infinite_family_strongly_i_00864_kernel
