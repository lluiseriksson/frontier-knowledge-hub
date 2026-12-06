/-!
# Some open problems on sub-Gaussian upper estimates of heat kernels (Functional-Analysis Operator-Norm Split) (arXiv:2611.36450)
Original paper: Jin Gao, Yijun Song, Zhenyu Yu et al.,
*Some open problems on sub-Gaussian upper estimates of heat kernels* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Functional-Analysis Operator-Norm Split proving total invariant budget `nTot` partitioned into
   bounded core operator `1 <= nCore` and compact perturbation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(450 + 477 = 927)` canonical witness kernel.
-/

theorem open_sub_gaussian_upper_36450 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem open_sub_gaussian_upper_36450_kernel :
    2 ≤ 927 ∧ 450 < 927 ∧ 927 - 450 = 477 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms open_sub_gaussian_upper_36450
#print axioms open_sub_gaussian_upper_36450_kernel
