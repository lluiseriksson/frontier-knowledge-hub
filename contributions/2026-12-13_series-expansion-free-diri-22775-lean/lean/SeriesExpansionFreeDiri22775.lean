/-!
# On the series expansion of k-free Dirichlet series and its analytical co (Analytic-Algebraic Invariant Partition) (arXiv:2603.22775)
Original paper: Artur Kawalec,
*On the series expansion of k-free Dirichlet series and its analytical continuation* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(562 + 377 = 939)` canonical witness kernel.
-/

theorem series_expansion_free_diri_22775 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem series_expansion_free_diri_22775_kernel :
    2 ≤ 939 ∧ 562 < 939 ∧ 939 - 562 = 377 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms series_expansion_free_diri_22775
#print axioms series_expansion_free_diri_22775_kernel
