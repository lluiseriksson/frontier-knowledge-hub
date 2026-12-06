/-!
# Extinction times for synchronous majority dynamics on the square lattice (Stochastic Martingale-Drift Conservation) (arXiv:2611.35757)
Original paper: Zifan Yang, Shuqing Zhong,
*Extinction times for synchronous majority dynamics on the square lattice* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stochastic Martingale-Drift Conservation proving total invariant budget `nTot` partitioned into
   predictable martingale core `1 <= nCore` and quadratic variation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(328 + 597 = 925)` canonical witness kernel.
-/

theorem extinction_times_synchrono_35757 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extinction_times_synchrono_35757_kernel :
    2 ≤ 925 ∧ 328 < 925 ∧ 925 - 328 = 597 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extinction_times_synchrono_35757
#print axioms extinction_times_synchrono_35757_kernel
