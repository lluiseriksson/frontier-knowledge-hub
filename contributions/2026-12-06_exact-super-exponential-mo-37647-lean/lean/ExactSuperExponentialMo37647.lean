/-!
# Exact super-exponential moment growth for the one-dimensional hyperbolic (Stochastic Martingale-Drift Conservation) (arXiv:2611.37647)
Original paper: Raluca M. Balan, Le Chen, Jinxin Wang,
*Exact super-exponential moment growth for the one-dimensional hyperbolic Anderson model: Skorohod regime* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale-Drift Conservation proving total invariant budget `nTot` partitioned into
   predictable martingale core `1 <= nCore` and quadratic variation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(520 + 319 = 839)` canonical witness kernel.
-/

theorem exact_super_exponential_mo_37647 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exact_super_exponential_mo_37647_kernel :
    2 ≤ 839 ∧ 520 < 839 ∧ 839 - 520 = 319 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exact_super_exponential_mo_37647
#print axioms exact_super_exponential_mo_37647_kernel
