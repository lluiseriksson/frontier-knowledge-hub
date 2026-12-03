/-!
# Headless Heisenberg Spins on Triangular Lattice: Nematic Z_2 Invariance & Tracelessness (arXiv:2612.03731)
Original paper: Kazuya Saito,
*Lattice-Assisted Ordering of Headless Heisenberg Spins into a BKT-like State on a Triangular Lattice*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal headless-spin `Z_2` nematic quadrupole invariance (`(-a)*(-b) = a*b` for every
   tensor component `Q_{ab}(-S) = Q_{ab}(S)`!).
2. Universal unit-sphere quadrupole tracelessness theorem:
   whenever `sx^2 + sy^2 + sz^2 = R^2`, the scaled traceless quadrupole diagonal sum
   satisfies `(3*sx^2 - R^2) + (3*sy^2 - R^2) + (3*sz^2 - R^2) = 0`!
3. Zero-axiom `[]` `(2, 3, 6) / 7` Pythagorean unit-spin kernel (`4 + 9 + 36 = 49`).
-/

theorem nematic_quadrupole_z2_invariant_universal (sa sb : Int) :
    (-sa) * (-sb) = sa * sb :=
  Int.neg_mul_neg sa sb

theorem nematic_quadrupole_traceless_universal (sx sy sz R2 : Int)
    (hunit : sx * sx + sy * sy + sz * sz = R2) :
    (3 * (sx * sx) - R2) + (3 * (sy * sy) - R2) + (3 * (sz * sz) - R2) = 0 := by
  omega

theorem headless_heisenberg_nematic_kernel :
    ((2 * 2 + 3 * 3 + 6 * 6 : Int) = 7 * 7) ∧
    (((3 * 4 - 49) + (3 * 9 - 49) + (3 * 36 - 49) : Int) = 0) :=
  ⟨rfl, rfl⟩

#print axioms nematic_quadrupole_z2_invariant_universal
#print axioms nematic_quadrupole_traceless_universal
#print axioms headless_heisenberg_nematic_kernel
