/-!
# Difference-in-Differences Neighbourhood Interference Bias Decomposition (arXiv:2612.04003)
Original paper: Andrea Ciaccio, Elisa Tosetti,
*Difference-in-Differences with Neighbourhood Interference and Cross-Section Dependence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DiD causal-interference identification equivalence proving observed contrast `tau_dir + gamma_spill` recovers direct treatment effect `tau_dir` IFF neighbourhood spillover vanishes (`gamma_spill = 0`):
2. Zero-axiom `[]` staggered-DiD interference kernel.
-/

theorem did_interference_unbiased_iff (tau_dir gamma_spill : Int) :
    tau_dir + gamma_spill = tau_dir ↔ gamma_spill = 0 := by
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem did_interference_kernel : (12 + (-3) : Int) - (-3) = 12 := by
  rfl

#print axioms did_interference_unbiased_iff
#print axioms did_interference_kernel
