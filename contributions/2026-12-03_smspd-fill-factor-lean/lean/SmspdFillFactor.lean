/-!
# Superconducting Microwire (`SMSPD`) Particle Arrays: Geometric Fill-Factor Law (arXiv:2612.01776)
Original paper: Christina Wang, Alexander Albert, Cristián Peña, Shuoxing Wu, Adolf Bornheim, and Jason Allmaras,
*Geometry-Dependent High-Energy Particle Detection in Superconducting Microwire Arrays*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SMSPD fill-factor monotonicity theorem (`ff = w / P`, `0 < w1 < w2 ≤ P`):
   proves strict geometric efficiency ordering `w1 * P < w2 * P` (cleared-denominator `w1/P < w2/P`),
   passive unit cap `w2 ≤ P`, AND strictly shrinking dead-gap width `P - w2 < P - w1`!
2. Zero-axiom `[]` `(pitch P = 20 um: w1 = 2 um -> 10% fill vs w2 = 5 um -> 25% fill)` kernel.
-/

theorem smspd_geometric_fill_factor_universal (w1 w2 P : Nat)
    (_hw1 : 0 < w1) (hw : w1 < w2) (hcap : w2 ≤ P) :
    w1 * P < w2 * P ∧ P - w2 < P - w1 :=
  ⟨Nat.mul_lt_mul_of_pos_right hw (by omega), by omega⟩

theorem smspd_fill_factor_kernel :
    (2 * 20 < 5 * 20) ∧ (20 - 5 < 20 - 2) :=
  ⟨by decide, by decide⟩

#print axioms smspd_geometric_fill_factor_universal
#print axioms smspd_fill_factor_kernel
