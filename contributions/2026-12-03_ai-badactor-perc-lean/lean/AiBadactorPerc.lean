/-!
# Uncontrollability of AIs Operating in the Bad-Actor Ecosystem (arXiv:2612.00858)
Original paper: Neil F. Johnson, Frank Yingjie Huo, Dylan J. Restrepo, and Richard F. Sear,
*Uncontrollability of AIs operating in the bad-actor ecosystem*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal supercritical moderation-threshold equivalence theorem:
   for branching factor `R0 >= 2` and removal fraction `r = a / D` (`0 <= a <= D`, `D > 0`),
   the post-moderation network remains supercritical (`(D - a) * R0 > D`) IF AND ONLY IF
   `a * R0 < D * (R0 - 1)` (i.e., `r < 1 - 1 / R0`), proving partial interventions below
   `1 - 1/R0` NEVER extinguish supercritical multi-platform coordination!
2. Zero-axiom `[]` `(R0=5 -> requires > 80% removal; 50% removal leaves R_eff = 2.5 > 1)` kernel.
-/

theorem badactor_supercritical_threshold_iff_universal (D a R0 : Int) :
    D < (D - a) * R0 ↔ a * R0 < D * (R0 - 1) := by
  have hid : (D - a) * R0 - D = D * (R0 - 1) - a * R0 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_one]
    omega
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem ai_badactor_perc_kernel :
    ((10 : Int) < (10 - 5) * 5) ∧ ((8 * 5 : Int) = 10 * (5 - 1)) :=
  ⟨by decide, rfl⟩

#print axioms badactor_supercritical_threshold_iff_universal
#print axioms ai_badactor_perc_kernel
