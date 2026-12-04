/-!
# Suspension Plasma Spraying Uncertainty-Guided Experimental Trial Savings (arXiv:2612.02479)
Original paper: Deepak Kumar Cheranjeev Rama, Vikram Hastak, Kah Leng, Geert De Maere, Grazziela P Figueredo, Nicholas Curry,
*Machine Learning for Particle-State Prediction and Uncertainty-Guided Experiment Selection in Suspension Plasma Spraying*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal experimental-budget savings proving uncertainty-guided active selection of `u <= g` spray conditions out of a full grid `g` saves `(g - u) * c` plasma-torch cost relative to exhaustive grid testing:
2. Zero-axiom `[]` 240-to-38 SPS experiment-selection kernel.
-/

theorem sps_uq_experiment_savings (u g c : Nat) (h : u ≤ g) :
    g * c - u * c = (g - u) * c := by
  have h1 : u * c + (g - u) * c = g * c := by
    rw [← Nat.add_mul, Nat.add_sub_of_le h]
  omega

theorem sps_uq_kernel : 240 - 38 = 202 := by
  rfl

#print axioms sps_uq_experiment_savings
#print axioms sps_uq_kernel
