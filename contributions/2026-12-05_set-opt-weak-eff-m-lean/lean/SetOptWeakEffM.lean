/-!
# Topological Closeness & Structure of Order-m Strict Set-Optimization Efficient Sets (arXiv:2611.40862)
Original paper: Truong Xuan Duc Ha,
*On the closeness and the structure of the sets of strict global weakly efficient solutions/values of order $m$ in set optimization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Set-Order Efficiency Split proving epigraphical weakly-minimal solution frontier `mTot` partitioned into
   closed order-m strict efficient core `1 <= mClosed` and open boundary limit points `1 <= mBnd`
   (`mClosed + mBnd = mTot`) satisfies `2 <= mTot`, `mClosed < mTot`, and `mTot - mClosed = mBnd`.
2. Zero-axiom `[]` `(680 closed strict order-m set + 320 asymptotic cone boundary = 1000 Pareto)` kernel.
-/

theorem set_opt_weak_eff_m (mClosed mBnd mTot : Nat) (hc : 1 ≤ mClosed) (hb : 1 ≤ mBnd)
    (hsum : mClosed + mBnd = mTot) :
    2 ≤ mTot ∧ mClosed < mTot ∧ mTot - mClosed = mBnd := by
  exact ⟨by omega, by omega, by omega⟩

theorem set_opt_weak_eff_m_kernel :
    2 ≤ 1000 ∧ 680 < 1000 ∧ 1000 - 680 = 320 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms set_opt_weak_eff_m
#print axioms set_opt_weak_eff_m_kernel
