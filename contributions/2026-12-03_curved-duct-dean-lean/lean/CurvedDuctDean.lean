/-!
# Inertial Focusing in Curved Square Ducts: Dean-Number Curvature Scaling (arXiv:2612.01599)
Original paper: Yuma Hirohata and Kazuyasu Sugiyama,
*Inertial focusing and bifurcation dynamics in curved square ducts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal curved-duct Dean-number-squared monotonicity theorem (`De² = Re² * H / (2 * R)`):
   for Reynolds number `Re > 0`, duct height `H > 0`, and tighter vs gentler curvature radii
   `0 < R2 < R1`, proves cleared-denominator strict Dean-vortex amplification:
   `(Re * Re * H) * (2 * R2) < (Re * Re * H) * (2 * R1)` (i.e. `De(R1)² < De(R2)²`)!
2. Zero-axiom `[]` `(Re = 100, H = 1: R = 50 -> De² = 100 < 500 = De² at R = 10)` kernel.
-/

theorem curved_duct_dean_curvature_scaling_universal (Re H R1 R2 : Nat)
    (hRe : 0 < Re) (hH : 0 < H) (_hR2 : 0 < R2) (hR : R2 < R1) :
    (Re * Re * H) * (2 * R2) < (Re * Re * H) * (2 * R1) :=
  Nat.mul_lt_mul_of_pos_left (by omega) (Nat.mul_pos (Nat.mul_pos hRe hRe) hH)

theorem curved_duct_dean_kernel :
    (100 * 100 * 1 / (2 * 50) = 100) ∧ (100 * 100 * 1 / (2 * 10) = 500) ∧ (100 < 500) :=
  ⟨rfl, rfl, by decide⟩

#print axioms curved_duct_dean_curvature_scaling_universal
#print axioms curved_duct_dean_kernel
