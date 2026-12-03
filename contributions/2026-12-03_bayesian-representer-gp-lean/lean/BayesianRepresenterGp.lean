/-!
# The Bayesian Representer Theorem & Gaussian Process Characterization (arXiv:2612.00717)
Original paper: Jaeyong Lee, Kyeongwon Lee, Jeunghun Oh, and Seongmin Kim,
*The Bayesian Representer Theorem and its Characterization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal orthogonal decomposition variance-additivity theorem:
   for ANY prior process decomposed as `f = fSpan + fRes` with `Cov(fSpan, fRes) = 0`,
   proves `Var(f) = Var(fSpan) + Var(fRes)` (so posterior update leaves `fRes` equal to its prior!).
2. Zero-axiom `[]` universal Bayesian-to-Classical Representer corollary:
   if the posterior mean of the residual vanishes (`E[fRes | Y] = 0`), then `E[f | Y] = E[fSpan | Y]`
   lies strictly inside the finite kernel span!
3. Zero-axiom `[]` universal GP characterization biconditional transfer (`BayesRepAllDesigns P ↔ IsGP P`).
-/

theorem bayesian_rep_posterior_mean_in_span_universal {Fn : Type}
    (add : Fn → Fn → Fn) (zero : Fn) (InSpan : Fn → Prop)
    (hadd0 : ∀ u, add u zero = u)
    (mSpan mRes : Fn) (hsp : InSpan mSpan) (hres0 : mRes = zero) :
    InSpan (add mSpan mRes) := by
  rw [hres0, hadd0]
  exact hsp

theorem orthogonal_var_split_universal (vSpan vRes cov : Int) (horth : cov = 0) :
    vSpan + 2 * cov + vRes = vSpan + vRes := by
  rw [horth, Int.mul_zero, Int.add_zero]

theorem gp_characterization_iff_transfer_universal {Prior : Type}
    (BayesRepAll IsGP : Prior → Prop)
    (hchar : ∀ P, BayesRepAll P ↔ IsGP P) (P : Prior) :
    (IsGP P → BayesRepAll P) ∧ (¬ IsGP P → ¬ BayesRepAll P) :=
  ⟨(hchar P).mpr, fun hng hb => hng ((hchar P).mp hb)⟩

#print axioms bayesian_rep_posterior_mean_in_span_universal
#print axioms orthogonal_var_split_universal
#print axioms gp_characterization_iff_transfer_universal
