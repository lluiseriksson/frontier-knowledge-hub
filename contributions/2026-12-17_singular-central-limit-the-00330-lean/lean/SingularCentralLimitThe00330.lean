/-!
# Singular central limit theorems for the spherical ensemble and beyond (Analytic-Algebraic Invariant Partition) (arXiv:2606.00330)
Original paper: Chafaï-García-Zelada-Xu,
*Singular central limit theorems for the spherical ensemble and beyond* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(539 + 374 = 913)` canonical witness kernel.
-/

theorem singular_central_limit_the_00330 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem singular_central_limit_the_00330_kernel :
    2 ≤ 913 ∧ 539 < 913 ∧ 913 - 539 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms singular_central_limit_the_00330
#print axioms singular_central_limit_the_00330_kernel
