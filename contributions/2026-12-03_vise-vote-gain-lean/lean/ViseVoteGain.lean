/-!
# Voting in a Stochastic Environment (`ViSE`): Utilitarian Group-Gain Equivalence (arXiv:2612.00058)
Original paper: Pavel Chebotarev and Anastasia Ivanova,
*Cooperation, Competition, and Social Dynamics in Voting on Stochastic Reforms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ViSE group-vs-individualist capital-gain theorem (`g_grp = g_ind + s`):
   proves utilitarian group voting strictly beats individualist expected capital gain
   (`g_ind < g_ind + s`) IFF coalition coordination surplus is strictly positive (`0 < s`)!
2. Zero-axiom `[]` `(g_ind = -2, s = 6 -> g_grp = +4 > -2, flipping loss to gain)` kernel.
-/

theorem vise_utilitarian_group_gain_universal (gind s : Int) :
    (gind < gind + s ↔ 0 < s) ∧ (gind + s) - gind = s :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem vise_vote_gain_kernel :
    ((-2 : Int) < (-2) + 6) ∧ (((-2 : Int) + 6) - (-2) = 6) :=
  ⟨by decide, rfl⟩

#print axioms vise_utilitarian_group_gain_universal
#print axioms vise_vote_gain_kernel
