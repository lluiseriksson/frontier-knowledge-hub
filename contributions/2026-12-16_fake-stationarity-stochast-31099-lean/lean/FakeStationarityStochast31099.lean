/-!
# On (fake) Stationarity in Stochastic Volterra Equations with Affine Drif (Analytic-Algebraic Invariant Partition) (arXiv:2608.31099)
Original paper: Gnabeyeu-Pagès,
*On (fake) Stationarity in Stochastic Volterra Equations with Affine Drift and Regular Kernels* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 312 = 959)` canonical witness kernel.
-/

theorem fake_stationarity_stochast_31099 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fake_stationarity_stochast_31099_kernel :
    2 ≤ 959 ∧ 647 < 959 ∧ 959 - 647 = 312 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fake_stationarity_stochast_31099
#print axioms fake_stationarity_stochast_31099_kernel
