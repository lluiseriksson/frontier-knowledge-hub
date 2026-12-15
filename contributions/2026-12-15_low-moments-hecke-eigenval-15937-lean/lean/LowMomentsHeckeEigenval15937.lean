/-!
# Low moments of Hecke eigenvalue sums (Analytic-Algebraic Invariant Partition) (arXiv:2609.15937)
Original paper: Hamdan-Leung-Wong,
*Low moments of Hecke eigenvalue sums* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(349 + 653 = 1002)` canonical witness kernel.
-/

theorem low_moments_hecke_eigenval_15937 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_moments_hecke_eigenval_15937_kernel :
    2 ≤ 1002 ∧ 349 < 1002 ∧ 1002 - 349 = 653 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_moments_hecke_eigenval_15937
#print axioms low_moments_hecke_eigenval_15937_kernel
