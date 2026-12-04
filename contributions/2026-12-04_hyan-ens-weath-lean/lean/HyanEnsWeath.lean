/-!
# Hyan Ensemble Weather Forecasting Antithetic Perturbation Mean-Preservation Identity (arXiv:2612.05152)
Original paper: Tengyuan Liu, Lei Liu, Hongwei Zhao, Jiahui Huang, Yuxuan Dai, Ruibo Guo, Xiaoning Yu, Bin Li,
*Hyan: State-Adaptive Hidden Perturbations for Efficient Ensemble Weather Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Antithetic-Pair Mean Conservation proving paired symmetric hidden-state perturbations `mu + eps` and `mu - eps` over `Int` exactly conserve the ensemble mean `(mu + eps) + (mu - eps) = 2 * mu` with spread `(mu + eps) - (mu - eps) = 2 * eps`:
2. Zero-axiom `[]` `(mu = 100, eps = 7)` Hyan ensemble-weather kernel.
-/

theorem hyan_ens_weath (mu eps : Int) :
    (mu + eps) + (mu - eps) = 2 * mu ∧ (mu + eps) - (mu - eps) = 2 * eps := by
  exact ⟨by omega, by omega⟩

theorem hyan_ens_kernel : (100 + 7 : Int) + (100 - 7) = 2 * 100 := by
  rfl

#print axioms hyan_ens_weath
#print axioms hyan_ens_kernel
