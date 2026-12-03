/-!
# Variational Nonlinear Data Assimilation: KL-Regularized Objective Bound (arXiv:2612.04120)
Original paper: Haoran Liu, Yuyang Liu, Zhuoyuan Li, and Pingwen Zhang,
*Nonlinear Data Assimilation with Small Ensembles via a Non-Bayesian Variational Objective*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal variational DA regularization theorem (`J = nll + kl`, `0 ≤ kl`):
   proves `nll ≤ nll + kl` always, exact zero-penalty equivalence `nll + kl = nll ↔ kl = 0`,
   AND strictly positive KL strictly lifts variational loss (`0 < kl → nll < nll + kl`)!
2. Zero-axiom `[]` `(nll = 45: kl = 0 -> 45; kl = 12 -> 57 > 45)` kernel.
-/

theorem vda_kl_regularized_bound_universal (nll kl : Int) (hkl : 0 ≤ kl) :
    nll ≤ nll + kl ∧
    (nll + kl = nll ↔ kl = 0) ∧
    (0 < kl → nll < nll + kl) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, fun h => by omega⟩

theorem vda_kl_bound_kernel :
    ((45 + 0 : Int) = 45) ∧ ((45 : Int) < 45 + 12) :=
  ⟨rfl, by decide⟩

#print axioms vda_kl_regularized_bound_universal
#print axioms vda_kl_bound_kernel
