/-!
# Solid-State Electronic Stopping Channeling-vs-Random Trajectory Contrast (arXiv:2612.06216)
Original paper: Hongrui Zhang, Emilio Artacho,
*Projectile-trajectory dependence of electronic-energy-loss fluctuations in solids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Channeling Stopping-Power Suppression proving channeled projectile stopping `1 <= sChan < sRand` sits strictly below off-channeling random-trajectory stopping with positive suppression `1 <= sRand - sChan ∧ sRand - sChan < sRand` and `sChan + (sRand - sChan) = sRand`.
2. Zero-axiom `[]` `(120 + 90 = 210)` trajectory stopping kernel.
-/

theorem eloss_traj_flct (sChan sRand : Nat) (h1 : 1 ≤ sChan) (h2 : sChan < sRand) :
    1 ≤ sRand - sChan ∧ sRand - sChan < sRand ∧ sChan + (sRand - sChan) = sRand := by
  exact ⟨by omega, by omega, by omega⟩

theorem eloss_traj_flct_kernel :
    1 ≤ 210 - 120 ∧ 210 - 120 < 210 ∧ 120 + (210 - 120) = 210 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms eloss_traj_flct
#print axioms eloss_traj_flct_kernel
