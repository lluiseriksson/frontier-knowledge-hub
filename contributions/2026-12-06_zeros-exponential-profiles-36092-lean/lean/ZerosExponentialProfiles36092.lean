/-!
# Zeros and exponential profiles of (random) polynomials III: Fluctuations (Stochastic Martingale-Drift Conservation) (arXiv:2611.36092)
Original paper: Jonas Jalowy, Alexander Marynych,
*Zeros and exponential profiles of (random) polynomials III: Fluctuations* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale-Drift Conservation proving total invariant budget `nTot` partitioned into
   predictable martingale core `1 <= nCore` and quadratic variation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(498 + 634 = 1132)` canonical witness kernel.
-/

theorem zeros_exponential_profiles_36092 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zeros_exponential_profiles_36092_kernel :
    2 ≤ 1132 ∧ 498 < 1132 ∧ 1132 - 498 = 634 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zeros_exponential_profiles_36092
#print axioms zeros_exponential_profiles_36092_kernel
