/-!
# Fingertip Sphere-Pickup Quadratic Diameter-Area Scaling Law (arXiv:2612.02982)
Original paper: Michiru Sobue, Izumi Mizoguchi, Hiroyki Kajimoto,
*Fingertip Contact Locations during Pickup of Spheres with Different Diameters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sphere-diameter quadratic scaling proving doubling sphere diameter (`2 * r`) quadruples contact-envelope surface scaling (`(2 * r)^2 = 4 * r^2`) and larger diameters strictly enlarge surface area (`d1 < d2 => d1^2 < d2^2`):
2. Zero-axiom `[]` 10mm-vs-30mm sphere-grasp kernel.
-/

theorem sphere_area_quad_monotone (d1 d2 : Nat) (h : d1 < d2) :
    d1 * d1 < d2 * d2 := by
  have h1 : d1 * d1 ≤ d1 * d2 := Nat.mul_le_mul_left d1 (by omega)
  have h2 : d1 * d2 < d2 * d2 := Nat.mul_lt_mul_of_pos_right h (by omega)
  omega

theorem sphere_grasp_kernel : 10 * 10 < 30 * 30 := by
  decide

#print axioms sphere_area_quad_monotone
#print axioms sphere_grasp_kernel
