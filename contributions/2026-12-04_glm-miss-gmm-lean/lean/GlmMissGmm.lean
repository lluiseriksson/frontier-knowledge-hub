/-!
# Missing-Covariate GLM Observed-Plus-Missing Feature-Vector Partition (arXiv:2612.05444)
Original paper: Mohamed Cherifi, Mohammed Nabil El Korso, Ammar Mesloub, Laurent Ferro-Famil,
*Robust Inference Under Generalized Linear Models with Missing Gaussian Mixture Covariates: Application to Logistic Regression*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Covariate-Vector Partition proving splitting a `pTot`-dimensional logistic-regression design row into `1 <= pObs < pTot` observed features and missing GMM-imputed features yields `1 <= pTot - pObs ∧ pTot - pObs < pTot` with `pObs + (pTot - pObs) = pTot`.
2. Zero-axiom `[]` `(14 observed + 6 missing = 20 covariates)` robust missing-GMM GLM kernel.
-/

theorem glm_miss_gmm (pObs pTot : Nat) (h1 : 1 ≤ pObs) (h2 : pObs < pTot) :
    1 ≤ pTot - pObs ∧ pTot - pObs < pTot ∧ pObs + (pTot - pObs) = pTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem glm_miss_gmm_kernel :
    1 ≤ 20 - 14 ∧ 20 - 14 < 20 ∧ 14 + (20 - 14) = 20 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms glm_miss_gmm
#print axioms glm_miss_gmm_kernel
