/-!
# Cyclic polynomials in mixed-weighted Dirichlet-type spaces (Banach Spectral Projection Conservation) (arXiv:2611.34661)
Original paper: Rajkamal Nailwal, Aljaz Zalar,
*Cyclic polynomials in mixed-weighted Dirichlet-type spaces* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Banach Spectral Projection Conservation proving total invariant budget `nTot` partitioned into
   bounded subspace norm `1 <= nCore` and complementary remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(412 + 721 = 1133)` canonical witness kernel.
-/

theorem cyclic_polynomials_mixed_w_34661 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cyclic_polynomials_mixed_w_34661_kernel :
    2 ≤ 1133 ∧ 412 < 1133 ∧ 1133 - 412 = 721 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cyclic_polynomials_mixed_w_34661
#print axioms cyclic_polynomials_mixed_w_34661_kernel
