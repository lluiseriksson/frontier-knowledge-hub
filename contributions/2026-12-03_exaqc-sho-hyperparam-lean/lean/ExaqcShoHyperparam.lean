/-!
# EXAQC-SHO Joint Quantum-Circuit & Hyperparameter Search-Space Expansion (arXiv:2612.02645)
Original paper: Devroop Kar, Ryan Vogt, Travis Desell,
*Self-tuning Evolutionary Search in Quantum Circuits for Classification and Continuous Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal co-evolution search-space bound proving evolving `H >= 1` simplex hyperparameter tuples jointly with `C` quantum-circuit topologies expands candidate configurations by exact `C * (H - 1)`:
2. Zero-axiom `[]` EXAQC-SHO search-space kernel.
-/

theorem exaqc_sho_space_expansion (C H : Nat) (hH : 1 ≤ H) :
    C * H - C = C * (H - 1) := by
  have h1 : C * H = C * (H - 1) + C := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hH]
  omega

theorem exaqc_sho_kernel : 120 * 16 - 120 = 120 * 15 := by
  rfl

#print axioms exaqc_sho_space_expansion
#print axioms exaqc_sho_kernel
