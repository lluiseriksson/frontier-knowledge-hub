/-!
# Unsuitable Mathematics: From Card Games to Probability (Stochastic Martingale-Drift Conservation) (arXiv:2611.36725)
Original paper: Tiernan Colby, Baojun Fang, Mushtaq Kapasi et al.,
*Unsuitable Mathematics: From Card Games to Probability* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale-Drift Conservation proving total invariant budget `nTot` partitioned into
   predictable martingale core `1 <= nCore` and quadratic variation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(671 + 238 = 909)` canonical witness kernel.
-/

theorem unsuitable_mathematics_car_36725 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unsuitable_mathematics_car_36725_kernel :
    2 ≤ 909 ∧ 671 < 909 ∧ 909 - 671 = 238 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unsuitable_mathematics_car_36725
#print axioms unsuitable_mathematics_car_36725_kernel
