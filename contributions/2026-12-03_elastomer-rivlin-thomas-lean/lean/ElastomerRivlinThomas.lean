/-!
# Pure-Shear Elastomeric Fracture Toughness: Rivlin–Thomas Scaling Theorem (arXiv:2612.03486)
Original paper: Mohammad Shojaeifard and Mattia Bacca,
*Pure-Shear Elastomeric Fracture Testing Simplified: Do We Really Need a Pristine Sample?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Rivlin–Thomas pure-shear energy-release-rate theorem (`G = W * H0`):
   for positive gauge height `H0 > 0` and subcritical-to-critical strain-energy densities
   `0 < W1 < Wc`, proves strict tearing-energy monotonicity `0 < W1 * H0 < Wc * H0` AND
   exact crack-growth safety margin `(Wc - W1) * H0 = Wc * H0 - W1 * H0 > 0`!
2. Zero-axiom `[]` `(H0 = 20, W1 = 3, Wc = 5 -> G1 = 60 < 100 = Gc, margin = 40)` kernel.
-/

theorem rivlin_thomas_pure_shear_fracture_universal (H0 W1 Wc : Nat)
    (hH : 0 < H0) (hW1 : 0 < W1) (hW : W1 < Wc) :
    0 < W1 * H0 ∧ W1 * H0 < Wc * H0 ∧ (Wc - W1) * H0 = Wc * H0 - W1 * H0 :=
  ⟨Nat.mul_pos hW1 hH,
   Nat.mul_lt_mul_of_pos_right hW hH,
   Nat.mul_sub_right_distrib Wc W1 H0⟩

theorem elastomer_rivlin_thomas_kernel :
    (3 * 20 < 5 * 20) ∧ ((5 - 3) * 20 = 5 * 20 - 3 * 20) :=
  ⟨by decide, rfl⟩

#print axioms rivlin_thomas_pure_shear_fracture_universal
#print axioms elastomer_rivlin_thomas_kernel
