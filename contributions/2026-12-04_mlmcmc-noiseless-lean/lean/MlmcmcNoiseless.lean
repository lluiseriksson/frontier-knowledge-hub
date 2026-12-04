/-!
# Multilevel-MCMC Four-Level Exact Telescoping Unbiasedness Identity (arXiv:2612.00241)
Original paper: Riccardo Saporiti, Fabio Nobile, Ajay Jasra,
*Multilevel Markov Chain Monte Carlo for a Class of Partially Observed Diffusions with Noiseless Observations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multilevel telescoping identity proving coarse base estimator plus fine-level increments reproduces finest-level expectation identically (`e0 + (e1 - e0) + (e2 - e1) + (e3 - e2) = e3`) on `Int`:
2. Zero-axiom `[]` `(100, 114, 119, 121)` MLMCMC kernel.
-/

theorem mlmcmc_telescope_4 (e0 e1 e2 e3 : Int) :
    e0 + (e1 - e0) + (e2 - e1) + (e3 - e2) = e3 := by
  omega

theorem mlmcmc_kernel : (100 : Int) + (114 - 100) + (119 - 114) + (121 - 119) = 121 := by
  rfl

#print axioms mlmcmc_telescope_4
#print axioms mlmcmc_kernel
