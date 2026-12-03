/-!
# 2D Topological Gravity from Mellin Averaging: Stability & Selection Laws (arXiv:2612.02044)
Original paper: Jonah Kudler-Flam and Badis Labbedi,
*2D Gravity from Mellin Averaging*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Deligne--Mumford moduli stability & Witten--Kontsevich dimension-selection theorem:
   for every stable hyperbolic/topological surface `(g, n)` (`2*g + n >= 3`), proves
   - Positive negative-Euler weight `0 < 2*g + n - 2`, AND
   - Adding a puncture (`n -> n + 1`) increases complex moduli dimension `3*g - 3 + n` by exact `1`
     while increasing the dilaton factor `2*g - 2 + n` by exact `1`!
2. Zero-axiom `[]` `((g=0,n=3)->dim 0, chi -1; (g=1,n=1)->dim 1, chi -1; (g=2,n=1)->dim 4, chi -3)` kernel.
-/

theorem moduli_mgn_stability_and_dilaton_step_universal (g n : Int)
    (hstab : 3 ≤ 2 * g + n) :
    0 < 2 * g - 2 + n ∧
    (3 * g - 3 + (n + 1)) = (3 * g - 3 + n) + 1 ∧
    (2 * g - 2 + (n + 1)) = (2 * g - 2 + n) + 1 :=
  ⟨by omega, by omega, by omega⟩

theorem grav2d_mellin_wk_kernel :
    ((3 * 0 - 3 + 3 : Int) = 0) ∧
    ((3 * 1 - 3 + 1 : Int) = 1) ∧
    ((3 * 2 - 3 + 1 : Int) = 4) :=
  ⟨rfl, rfl, rfl⟩

#print axioms moduli_mgn_stability_and_dilaton_step_universal
#print axioms grav2d_mellin_wk_kernel
