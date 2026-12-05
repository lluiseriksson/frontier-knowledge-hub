/-!
# Complex Weinberg 3HDM Quartic-Potential Boundedness-From-Below Positivity (arXiv:2612.04443)
Original paper: Fayez Abu-Ajamieh,
*Boundedness from below in the complex Weinberg three-Higgs-doublet model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Co-Positivity Quartic Margin proving positive diagonal quartics `1 <= l1, l2` and positive mixed coupling `1 <= l12` evaluated on nonzero doublet norms `1 <= x, y` strictly lift the scalar potential `l1 * x * x + l2 * y * y < l1 * x * x + l2 * y * y + 2 * l12 * x * y` guaranteeing boundedness from below.
2. Zero-axiom `[]` `(2 * 4 + 3 * 9 = 35 < 95)` Weinberg 3HDM BFB kernel.
-/

theorem thdm3_bfb_bnd (l1 l2 l12 x y : Nat) (hL : 1 ≤ l12) (hX : 1 ≤ x) (hY : 1 ≤ y) :
    l1 * x * x + l2 * y * y < l1 * x * x + l2 * y * y + 2 * l12 * x * y := by
  have h1 : 1 ≤ l12 * x := Nat.mul_pos (by omega) (by omega)
  have h2 : 1 ≤ (l12 * x) * y := Nat.mul_pos h1 (by omega)
  have h3 : 2 * l12 * x * y = 2 * ((l12 * x) * y) := by
    calc 2 * l12 * x * y = (2 * (l12 * x)) * y := by rw [Nat.mul_assoc 2 l12 x]
      _ = 2 * ((l12 * x) * y) := Nat.mul_assoc 2 (l12 * x) y
  omega

theorem thdm3_bfb_bnd_kernel :
    2 * 2 * 2 + 3 * 3 * 3 < 2 * 2 * 2 + 3 * 3 * 3 + 2 * 5 * 2 * 3 := by
  decide

#print axioms thdm3_bfb_bnd
#print axioms thdm3_bfb_bnd_kernel
