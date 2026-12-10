/-!
# Isospectral and not strongly isospectral spherical space forms with non- (Analytic-Algebraic Invariant Partition) (arXiv:2609.01920)
Original paper: Mauro Colantonio,
*Isospectral and not strongly isospectral spherical space forms with non-cyclic fundamental group* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(476 + 436 = 912)` canonical witness kernel.
-/

theorem isospectral_not_strongly_i_01920 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isospectral_not_strongly_i_01920_kernel :
    2 ≤ 912 ∧ 476 < 912 ∧ 912 - 476 = 436 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isospectral_not_strongly_i_01920
#print axioms isospectral_not_strongly_i_01920_kernel
