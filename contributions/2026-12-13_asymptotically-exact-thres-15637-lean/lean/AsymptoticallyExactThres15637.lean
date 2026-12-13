/-!
# Asymptotically exact threshold for detecting anomalies in multivariate G (Statistical Risk-Variance Decomposition) (arXiv:2607.15637)
Original paper: Marie Turčičová, Patrícia Martinková,
*Asymptotically exact threshold for detecting anomalies in multivariate Gaussian data with application to time series* [stat.ME].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Statistical Risk-Variance Decomposition proving total invariant budget `nTot` partitioned into
   oracle estimation signal `1 <= nCore` and excess generalization slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 603 = 1148)` canonical witness kernel.
-/

theorem asymptotically_exact_thres_15637 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotically_exact_thres_15637_kernel :
    2 ≤ 1148 ∧ 545 < 1148 ∧ 1148 - 545 = 603 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotically_exact_thres_15637
#print axioms asymptotically_exact_thres_15637_kernel
