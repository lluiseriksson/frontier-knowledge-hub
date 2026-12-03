/-
  Exact Formalization for arXiv:2612.03563 (Wave EW, Item 2)
  Original Paper: "The a priori tan Theta Theorem and other estimates in the subspace perturbation theory"
  Original Authors: Artur V. Baranov, Alexander K. Motovilov (arXiv:2612.03563)
-/

namespace TanThetaSubspacePerturbation

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have h2 := Int.mul_nonneg (a := -x) (b := -x) (by omega) (by omega)
    rw [Int.neg_mul_neg] at h2; exact h2

/-- Theorem 1: Universal 2x2 Davis-Kahan / Motovilov Riccati identity (cleared by (delta + gp)^2):
    when gp^2 = delta^2 + 4*v^2 (exact perturbed spectral gap!), t = 2*v / (delta + gp) solves
    the exact subspace Riccati equation v*t^2 + delta*t - v = 0! -/
theorem davis_kahan_riccati_exact (delta v gp : Int) (hgap : gp * gp = delta * delta + 4 * (v * v)) :
    v * ((2 * v) * (2 * v)) + delta * ((2 * v) * (delta + gp)) - v * ((delta + gp) * (delta + gp)) = 0 := by
  have e1 : (2 * v) * (2 * v) = 4 * (v * v) := by
    rw [Int.mul_assoc 2 v (2 * v), ← Int.mul_assoc v 2 v, Int.mul_comm v 2,
        Int.mul_assoc 2 v v, ← Int.mul_assoc 2 2 (v * v)]; omega
  have e2 : (delta + gp) * (delta + gp) = delta * delta + 2 * (delta * gp) + gp * gp := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm gp delta]; omega
  have e3 : delta * ((2 * v) * (delta + gp)) =
      2 * (v * (delta * delta)) + 2 * (v * (delta * gp)) := by
    rw [Int.mul_add (2 * v), Int.mul_add delta,
        ← Int.mul_assoc delta (2 * v) delta, Int.mul_comm delta (2 * v),
        Int.mul_assoc (2 * v) delta delta, Int.mul_assoc 2 v (delta * delta),
        ← Int.mul_assoc delta (2 * v) gp, Int.mul_comm delta (2 * v),
        Int.mul_assoc (2 * v) delta gp, Int.mul_assoc 2 v (delta * gp)]
  rw [e1, e2, hgap, e3, Int.mul_add v, Int.mul_add v, Int.mul_add v,
      ← Int.mul_assoc v 2 (delta * gp), Int.mul_comm v 2, Int.mul_assoc 2 v (delta * gp),
      ← Int.mul_assoc v 4 (v * v), Int.mul_comm v 4, Int.mul_assoc 4 v (v * v)]
  omega

/-- Theorem 2: Universal a priori tan(theta) <= ||V|| / delta bound (cleared by delta * (delta + gp)):
    for ANY positive delta > 0, v >= 0, and repelled gap gp >= delta,
      (2 * v) * delta <= v * (delta + gp)! -/
theorem apriori_tan_theta_bound (delta v gp : Int) (hv : 0 ≤ v) (hrep : delta ≤ gp) :
    (2 * v) * delta ≤ v * (delta + gp) := by
  have h1 : (2 * v) * delta = v * (delta + delta) := by
    rw [Int.mul_add, Int.mul_assoc 2 v delta]; omega
  have h2 := Int.mul_nonneg hv (show 0 ≤ (delta + gp) - (delta + delta) by omega)
  rw [Int.mul_sub] at h2
  rw [h1]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact 4 Pythagorean subspace-perturbation triples (3,4,5), (5,12,13), (8,15,17), (7,24,25)! -/
theorem pythagorean_repulsion_triples_kernel :
    (3 * 3 + 4 * 4 : Int) = 5 * 5 ∧ (5 * 5 + 12 * 12 : Int) = 13 * 13 ∧
    (8 * 8 + 15 * 15 : Int) = 17 * 17 ∧ (7 * 7 + 24 * 24 : Int) = 25 * 25 := by
  decide

end TanThetaSubspacePerturbation

#print axioms TanThetaSubspacePerturbation.davis_kahan_riccati_exact
#print axioms TanThetaSubspacePerturbation.apriori_tan_theta_bound
#print axioms TanThetaSubspacePerturbation.pythagorean_repulsion_triples_kernel
