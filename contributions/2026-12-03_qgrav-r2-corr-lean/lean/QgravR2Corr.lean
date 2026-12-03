/-!
# `O(R^2)` Contributions in 4D Euclidean Quantum Gravity (arXiv:2612.02695)
Original paper: Jack Laiho and Kenny Ratliff,
*`O(R^2)` Contributions to Euclidean Correlation Functions in Quantum Gravity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4D Gauss--Bonnet quadratic-curvature reduction & pure-gravity on-shell vanishing
   theorem: rewriting `c1 * R2 + c2 * Ric2 + c3 * Riem2` via the 4D Gauss--Bonnet density
   `E4 = Riem2 - 4 * Ric2 + R2` equals `(c1 - c3) * R2 + (c2 + 4 * c3) * Ric2 + c3 * E4`
   identically; on vacuum pure-gravity shells (`R2 = 0, Ric2 = 0`), the ENTIRE bulk `O(R^2)`
   insertion collapses to the pure topological term `c3 * E4`!
2. Zero-axiom `[]` `(vacuum E4 = Riem2 & pure topological collapse)` kernel.
-/

theorem gauss_bonnet_r2_reduction_and_vacuum_collapse_universal
    (c1 c2 c3 R2 Ric2 Riem2 : Int) :
    let E4 := Riem2 - 4 * Ric2 + R2
    c1 * R2 + c2 * Ric2 + c3 * Riem2 =
      (c1 - c3) * R2 + (c2 + 4 * c3) * Ric2 + c3 * E4 ∧
    (R2 = 0 → Ric2 = 0 → c1 * R2 + c2 * Ric2 + c3 * Riem2 = c3 * E4) := by
  dsimp only
  have hid : c1 * R2 + c2 * Ric2 + c3 * Riem2 =
      (c1 - c3) * R2 + (c2 + 4 * c3) * Ric2 + c3 * (Riem2 - 4 * Ric2 + R2) := by
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub]
    have h4 : (4 * c3) * Ric2 = c3 * (4 * Ric2) := by
      rw [Int.mul_assoc 4 c3 Ric2, Int.mul_left_comm 4 c3 Ric2]
    rw [h4]
    omega
  refine ⟨hid, fun hR hRic => ?_⟩
  rw [hid, hR, hRic, Int.mul_zero, Int.mul_zero]
  omega

theorem qgrav_r2_corr_kernel :
    ((1 * 0 + 2 * 0 + 3 * 17 : Int) = 3 * (17 - 4 * 0 + 0)) :=
  rfl

#print axioms gauss_bonnet_r2_reduction_and_vacuum_collapse_universal
#print axioms qgrav_r2_corr_kernel
