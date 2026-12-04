/-!
# PIVOT Articulated-Object Part-Wise Volume-Density Mass Monotonicity (arXiv:2612.02921)
Original paper: Junhyeok Lee, Yuseong Cheon, Sangwoo Han, Chihun Yu, Hyesung Lee, Jeongseob Lee,
*PIVOT: Part-Wise Identification of Volume-Aware Density for Articulated Objects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-part density-identification monotonicity proving bounded part densities `r1 <= r1'`, `r2 <= r2'` yield exact composite mass ordering `r1 * v1 + r2 * v2 <= r1' * v1 + r2' * v2`:
2. Zero-axiom `[]` articulated two-link density kernel.
-/

theorem pivot_part_mass_monotonic (r1 r1' v1 r2 r2' v2 : Nat)
    (h1 : r1 ≤ r1') (h2 : r2 ≤ r2') :
    r1 * v1 + r2 * v2 ≤ r1' * v1 + r2' * v2 := by
  have hm1 : r1 * v1 ≤ r1' * v1 := Nat.mul_le_mul_right v1 h1
  have hm2 : r2 * v2 ≤ r2' * v2 := Nat.mul_le_mul_right v2 h2
  omega

theorem pivot_mass_kernel : 12 * 30 + 8 * 50 = 760 := by
  rfl

#print axioms pivot_part_mass_monotonic
#print axioms pivot_mass_kernel
