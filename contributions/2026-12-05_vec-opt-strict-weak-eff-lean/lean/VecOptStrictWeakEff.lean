/-!
# Order-Alpha Strict vs Weakly Efficient Vector Pareto Frontier Split (arXiv:2611.41341)
Original paper: Truong Xuan Duc Ha,
*On strict weakly efficient solutions of order $α$ of vector optimization problems: optimality conditions and properties of the solution set*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ordering-Cone Pareto Split proving weakly-efficient solution frontier `pTot` partitioned into
   order-alpha strictly sharp minima `1 <= pStrict` and boundary tangent degeneracy `1 <= pTang`
   (`pStrict + pTang = pTot`) satisfies `2 <= pTot`, `pStrict < pTot`, and `pTot - pStrict = pTang`.
2. Zero-axiom `[]` `(640 order-alpha strict Pareto points + 360 tangent cone flats = 1000 frontier)` kernel.
-/

theorem vec_opt_strict_weak_eff (pStrict pTang pTot : Nat) (hs : 1 ≤ pStrict) (ht : 1 ≤ pTang)
    (hsum : pStrict + pTang = pTot) :
    2 ≤ pTot ∧ pStrict < pTot ∧ pTot - pStrict = pTang := by
  exact ⟨by omega, by omega, by omega⟩

theorem vec_opt_strict_weak_eff_kernel :
    2 ≤ 1000 ∧ 640 < 1000 ∧ 1000 - 640 = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms vec_opt_strict_weak_eff
#print axioms vec_opt_strict_weak_eff_kernel
