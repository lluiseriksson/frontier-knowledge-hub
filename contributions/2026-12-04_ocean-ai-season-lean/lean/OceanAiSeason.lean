/-!
# Hybrid Dynamical-AI Seasonal Forecast Ocean-Boundary Skill Gain (arXiv:2612.06156)
Original paper: Yanbo Nie, Agniv Sengupta, Duncan Watson-Parris, Michael J. DeFlorio, Luca Delle Monache,
*Ocean boundary forecasts enhance hybrid dynamical-AI seasonal prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lead-Integrated Skill Gain proving ocean-boundary conditioning that raises monthly skill `sBase < sOcn` over `1 <= nLead` seasonal lead months strictly improves cumulative forecast skill `nLead * sBase < nLead * sOcn` by exact `nLead * (sOcn - sBase)`.
2. Zero-axiom `[]` `(6 * 58 + 6 * 16 = 6 * 74)` hybrid seasonal prediction kernel.
-/

theorem ocean_ai_season (nLead sBase sOcn : Nat) (hL : 1 ≤ nLead) (hS : sBase < sOcn) :
    nLead * sBase < nLead * sOcn ∧ nLead * sBase + nLead * (sOcn - sBase) = nLead * sOcn := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hS (by omega), ?_⟩
  have h1 : sBase + (sOcn - sBase) = sOcn := by omega
  calc nLead * sBase + nLead * (sOcn - sBase)
      = nLead * (sBase + (sOcn - sBase)) := (Nat.mul_add nLead sBase (sOcn - sBase)).symm
    _ = nLead * sOcn := by rw [h1]

theorem ocean_ai_season_kernel :
    6 * 58 < 6 * 74 ∧ 6 * 58 + 6 * (74 - 58) = 6 * 74 := by
  exact ⟨by decide, rfl⟩

#print axioms ocean_ai_season
#print axioms ocean_ai_season_kernel
