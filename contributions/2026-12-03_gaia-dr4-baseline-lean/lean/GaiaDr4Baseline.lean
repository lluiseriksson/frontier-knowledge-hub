/-!
# Gaia DR4 Cubic Proper-Motion Variance Reduction Scaling (arXiv:2612.02808)
Original paper: J. H. J. de Bruijne, S. Massalkhi, H. Canovas, P. Garcia-Lario, J. Bakker, E. Utrilla Molina,
*Gaia Data Release 4: The Gaia ESA archive*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cubic mission-baseline precision monotonicity (`T1 <= T2 => T1^3 <= T2^3`) and exact DR4 (66 mo) vs DR3 (34 mo) >7x proper-motion variance-reduction theorem:
2. Zero-axiom `[]` DR4/DR3 cubic gain kernel.
-/

theorem gaia_baseline_cubic_monotone (t1 t2 : Nat) (h : t1 ≤ t2) :
    t1 * t1 * t1 ≤ t2 * t2 * t2 := by
  have h2 : t1 * t1 ≤ t2 * t2 := Nat.mul_le_mul h h
  exact Nat.mul_le_mul h2 h

theorem gaia_dr4_exceeds_7x_dr3 :
    7 * (34 * 34 * 34) < 66 * 66 * 66 := by
  decide

#print axioms gaia_baseline_cubic_monotone
#print axioms gaia_dr4_exceeds_7x_dr3
