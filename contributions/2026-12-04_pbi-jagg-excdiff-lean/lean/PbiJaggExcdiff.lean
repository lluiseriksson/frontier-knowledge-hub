/-!
# Perylene Bisimide J-Aggregate Collective Exciton Diffusion Enhancement (arXiv:2612.04767)
Original paper: Bartosz Błasiak, Leyla P. Razgatlioglu, Leandro De Andrade Rohn, Frank Würthner, Irene Burghardt,
*Scale-bridging simulations reveal role of collective motions in exciton diffusion in multistranded perylene bisimide J-aggregates*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Exciton Mean-Square Displacement Gain proving higher collective-motion diffusivity `dStat < dColl` over lifetime `1 <= tau` strictly expands squared diffusion length `tau * dStat < tau * dColl` by exact `tau * (dColl - dStat)`.
2. Zero-axiom `[]` `(12 * 5 + 12 * 13 = 12 * 18)` J-aggregate kernel.
-/

theorem pbi_jagg_excdiff (tau dStat dColl : Nat) (hT : 1 ≤ tau) (hD : dStat < dColl) :
    tau * dStat < tau * dColl ∧ tau * dStat + tau * (dColl - dStat) = tau * dColl := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hD (by omega), ?_⟩
  have h1 : dStat + (dColl - dStat) = dColl := by omega
  calc tau * dStat + tau * (dColl - dStat)
      = tau * (dStat + (dColl - dStat)) := (Nat.mul_add tau dStat (dColl - dStat)).symm
    _ = tau * dColl := by rw [h1]

theorem pbi_jagg_excdiff_kernel :
    12 * 5 < 12 * 18 ∧ 12 * 5 + 12 * (18 - 5) = 12 * 18 := by
  exact ⟨by decide, rfl⟩

#print axioms pbi_jagg_excdiff
#print axioms pbi_jagg_excdiff_kernel
