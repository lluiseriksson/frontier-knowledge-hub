/-!
# Dissipative Self-Interacting Dark Matter (dSIDM): Inelastic Momentum & Energy Loss (arXiv:2612.02780)
Original paper: Yash Koushal, Arka Banerjee, and Susmita Adhikari,
*Cosmological N-Body Simulations of Dissipative Self-Interacting Dark Matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-body dSIDM inelastic-scattering conservation & dissipation theorem:
   for center-of-mass velocity `v`, relative velocity `u != 0`, and restitution fraction `r / D`
   (`0 <= r < D`), proves:
   - Exact momentum conservation `(D*v + r*u) + (D*v - r*u) = 2 * (D * v)`,
   - Exact kinetic-energy dissipation
     `((D*v + D*u)^2 + (D*v - D*u)^2) - ((D*v + r*u)^2 + (D*v - r*u)^2) = 2 * (D^2 - r^2) * u^2 > 0`!
2. Zero-axiom `[]` `(D=2, r=1, u=4 -> dissipation = 2*(4-1)*16 = 96 > 0)` kernel.
-/

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  match Int.decLt 0 x with
  | isTrue h => exact Int.mul_pos h h
  | isFalse h =>
      have hneg : 0 < -x := by omega
      have h1 : 0 < (-x) * (-x) := Int.mul_pos hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem dsidm_inelastic_collision_dissipation_universal (D r v u : Int)
    (hr0 : 0 ≤ r) (hrD : r < D) (hu : u ≠ 0) :
    (D * v + r * u) + (D * v - r * u) = 2 * (D * v) ∧
    ((D * v + D * u) * (D * v + D * u) + (D * v - D * u) * (D * v - D * u)) -
    ((D * v + r * u) * (D * v + r * u) + (D * v - r * u) * (D * v - r * u)) =
      2 * ((D * D - r * r) * (u * u)) ∧
    0 < 2 * ((D * D - r * r) * (u * u)) := by
  have hsumsq : ∀ a b : Int, (a + b) * (a + b) + (a - b) * (a - b) = 2 * (a * a) + 2 * (b * b) := by
    intro a b
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have hc : b * a = a * b := Int.mul_comm b a
    rw [hc]; omega
  have hdis : ((D * v + D * u) * (D * v + D * u) + (D * v - D * u) * (D * v - D * u)) -
      ((D * v + r * u) * (D * v + r * u) + (D * v - r * u) * (D * v - r * u)) =
      2 * ((D * D - r * r) * (u * u)) := by
    rw [hsumsq (D * v) (D * u), hsumsq (D * v) (r * u)]
    have h1 : (D * u) * (D * u) = (D * D) * (u * u) := by
      rw [Int.mul_assoc D u (D * u), Int.mul_left_comm u D u, ← Int.mul_assoc D D (u * u)]
    have h2 : (r * u) * (r * u) = (r * r) * (u * u) := by
      rw [Int.mul_assoc r u (r * u), Int.mul_left_comm u r u, ← Int.mul_assoc r r (u * u)]
    rw [h1, h2, Int.sub_mul (D * D) (r * r) (u * u), Int.mul_sub 2]; omega
  have hdr : 0 < D * D - r * r := by
    have hf : D * D - r * r = (D - r) * (D + r) := by
      simp only [Int.sub_mul, Int.mul_add]; rw [Int.mul_comm r D]; omega
    have hp : 0 < (D - r) * (D + r) := Int.mul_pos (by omega) (by omega)
    omega
  have hu2 : 0 < u * u := sq_pos_of_ne u hu
  have hpos : 0 < 2 * ((D * D - r * r) * (u * u)) := Int.mul_pos (by omega) (Int.mul_pos hdr hu2)
  exact ⟨by omega, hdis, hpos⟩

theorem dsidm_inelastic_kernel :
    ((0 : Int) < 2 * ((2 * 2 - 1 * 1) * (4 * 4))) ∧
    ((2 * ((2 * 2 - 1 * 1) * (4 * 4)) : Int) = 96) :=
  ⟨by decide, rfl⟩

#print axioms dsidm_inelastic_collision_dissipation_universal
#print axioms dsidm_inelastic_kernel
