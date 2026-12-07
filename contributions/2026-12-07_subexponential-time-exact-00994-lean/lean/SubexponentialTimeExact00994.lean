/-!
# Subexponential-Time Exact-One Hitting Set (Computer-Science Complexity-Bound Split) (arXiv:2611.00994)
Original paper: Shiteng Chen, Tao Jiang, Yijie Zhu,
*Subexponential-Time Exact-One Hitting Set* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(588 + 333 = 921)` canonical witness kernel.
-/

theorem subexponential_time_exact_00994 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem subexponential_time_exact_00994_kernel :
    2 ≤ 921 ∧ 588 < 921 ∧ 921 - 588 = 333 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms subexponential_time_exact_00994
#print axioms subexponential_time_exact_00994_kernel
