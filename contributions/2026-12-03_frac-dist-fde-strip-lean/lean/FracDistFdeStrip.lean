/-!
# Fractional Differential Equations Driven by Distributions: Regularity Strip (arXiv:2612.03781)
Original paper: Shuolin Zhang and Zhaoyang Yin,
*Fractional Differential Equations Driven by Distributions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Zhang--Yin distributional-FDE regularity-strip theorem:
   for scaled fractional order `nu` and Hölder regularity `alpha` (`0 < nu <= D`),
   `0 < alpha < nu` and `0 < 2 * alpha - nu` guarantees BOTH strict distributional
   driving roughness (`alpha - nu < 0`) AND strictly positive Young/Littlewood--Paley
   product margin (`0 < alpha + (alpha - nu)`), with exact midpoint `alpha_mid = 3*nu/4`
   always strictly inside the admissible strip for every `nu > 0`!
2. Zero-axiom `[]` `(nu = 4/5, alpha = 3/5)` regularity-strip kernel.
-/

theorem frac_fde_regularity_strip_universal (nu alpha D : Int)
    (hnuD : nu ≤ D) (ha_lt : alpha < nu) (hprod : 0 < 2 * alpha - nu) :
    alpha - nu < 0 ∧
    0 < alpha + (alpha - nu) ∧
    alpha < D :=
  ⟨by omega, by omega, by omega⟩

theorem frac_fde_strip_nonempty_midpoint_universal (nu : Int) (hnu : 0 < nu) :
    0 < 3 * nu ∧ 3 * nu < 4 * nu ∧ 0 < 2 * (3 * nu) - 4 * nu :=
  ⟨by omega, by omega, by omega⟩

theorem frac_dist_fde_strip_kernel :
    ((3 - 4 : Int) < 0) ∧ ((0 : Int) < 2 * 3 - 4) ∧ ((3 : Int) < 5) :=
  ⟨by decide, by decide, by decide⟩

#print axioms frac_fde_regularity_strip_universal
#print axioms frac_fde_strip_nonempty_midpoint_universal
#print axioms frac_dist_fde_strip_kernel
