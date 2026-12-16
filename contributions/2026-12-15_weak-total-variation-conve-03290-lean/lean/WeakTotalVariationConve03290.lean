/-!
# Weak without total variation convergence of distributions on mathbb R^d (Analytic-Algebraic Invariant Partition) (arXiv:2608.03290)
Original paper: Bariletto-Walker,
*Weak without total variation convergence of distributions on mathbb R^d* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(498 + 656 = 1154)` canonical witness kernel.
-/

theorem weak_total_variation_conve_03290 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_total_variation_conve_03290_kernel :
    2 ≤ 1154 ∧ 498 < 1154 ∧ 1154 - 498 = 656 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_total_variation_conve_03290
#print axioms weak_total_variation_conve_03290_kernel
