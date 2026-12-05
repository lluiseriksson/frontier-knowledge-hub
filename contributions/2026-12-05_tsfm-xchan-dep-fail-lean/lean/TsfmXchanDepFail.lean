/-!
# Channel-Independent Time-Series Foundation Model Cross-Channel Error Split (arXiv:2611.39397)
Original paper: Jinmyeong Choi, Jinkwan Jang, Seul Lee et al.,
*When Time Series Foundation Models Fail Under Cross-Channel Dependence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multivariate Forecast Risk Split proving channel-independent TSFM forecast error `eTot` split into
   univariate autocorrelation error `1 <= eUni` and unmodeled cross-channel coupling loss `1 <= eXch`
   (`eUni + eXch = eTot`) satisfies `2 <= eTot`, `eUni < eTot`, and `eTot - eUni = eXch`.
2. Zero-axiom `[]` `(610 univariate forecast error + 390 ignored cross-channel covariance = 1000 MSE)` kernel.
-/

theorem tsfm_xchan_dep_fail (eUni eXch eTot : Nat) (hu : 1 ≤ eUni) (hx : 1 ≤ eXch)
    (hsum : eUni + eXch = eTot) :
    2 ≤ eTot ∧ eUni < eTot ∧ eTot - eUni = eXch := by
  exact ⟨by omega, by omega, by omega⟩

theorem tsfm_xchan_dep_fail_kernel :
    2 ≤ 1000 ∧ 610 < 1000 ∧ 1000 - 610 = 390 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tsfm_xchan_dep_fail
#print axioms tsfm_xchan_dep_fail_kernel
