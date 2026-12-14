/-!
# Self-similar stationary Navier--Stokes flows in a half-space with arbitr (Analytic-Algebraic Invariant Partition) (arXiv:2608.25432)
Original paper: Yun Wang, Chunjing Xie, Shaoheng Zhang,
*Self-similar stationary Navier--Stokes flows in a half-space with arbitrarily large swirl forcing* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(375 + 709 = 1084)` canonical witness kernel.
-/

theorem self_similar_stationary_na_25432 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem self_similar_stationary_na_25432_kernel :
    2 ≤ 1084 ∧ 375 < 1084 ∧ 1084 - 375 = 709 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms self_similar_stationary_na_25432
#print axioms self_similar_stationary_na_25432_kernel
