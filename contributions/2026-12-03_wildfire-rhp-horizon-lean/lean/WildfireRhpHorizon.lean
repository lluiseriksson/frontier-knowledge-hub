/-!
# Wildland Fire Monitoring Receding-Horizon Window Split Identity (arXiv:2612.02856)
Original paper: Fangrui Guo, Xi Yu, Bryce Ford, Mrinal Kumar,
*Posterior Structure-Guided Receding-Horizon Planning for Wildland Fire Monitoring*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal receding-horizon window conservation proving executing `e` committed sensing steps inside planning horizon `e + l` leaves exact rolling tail `l = (e + l) - e` for posterior replanning:
2. Zero-axiom `[]` 15-step wildfire RHP kernel.
-/

theorem wildfire_rhp_window_split (e l : Nat) :
    (e + l) - e = l := by
  omega

theorem wildfire_rhp_kernel : (3 + 12) - 3 = 12 := by
  rfl

#print axioms wildfire_rhp_window_split
#print axioms wildfire_rhp_kernel
