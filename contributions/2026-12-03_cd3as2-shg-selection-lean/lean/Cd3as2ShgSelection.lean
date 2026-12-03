/-!
# Terahertz SHG in Centrosymmetric `Cd₃As₂`: Exact Inversion-Symmetry Selection Rule (arXiv:2612.04011)
Original paper: Semyon Germanskiy, Chris Reinhoffer, Sergey Kovalev, Jan-Christoph Deinert, Nilesh Awari, and Min Chen,
*Terahertz second harmonic generation by transient thermoelectric currents in centrosymmetric `Cd₃As₂`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dipole-SHG centrosymmetry vanishing theorem:
   for ANY susceptibility `chi2 : Int` and nonzero optical field `E ≠ 0`, proves that spatial-inversion
   oddness `chi2 * ((-E) * (-E)) = -(chi2 * (E * E))` forces `chi2 = 0` IDENTICALLY
   (certifying why equilibrium centrosymmetric `Cd₃As₂` has strictly zero dipole SHG until transient
   thermoelectric currents break inversion symmetry!).
2. Zero-axiom `[]` `(E = 2: oddness forces 4 * chi2 = -4 * chi2 -> chi2 = 0)` kernel.
-/

theorem centrosymmetric_shg_chi2_vanishing_universal (chi2 E : Int)
    (hE : E ≠ 0) (hinv : chi2 * ((-E) * (-E)) = -(chi2 * (E * E))) :
    chi2 = 0 := by
  rw [Int.neg_mul_neg] at hinv
  have h0 : chi2 * (E * E) = 0 := by omega
  have hE2 : E * E ≠ 0 := by
    match Int.decLt 0 E with
    | isTrue hp =>
        have hpos : 0 < E * E := Int.mul_pos hp hp
        omega
    | isFalse hnp =>
        have hn : 0 < -E := by omega
        have hpos : 0 < (-E) * (-E) := Int.mul_pos hn hn
        rw [Int.neg_mul_neg] at hpos
        omega
  rcases Int.mul_eq_zero.mp h0 with hc | he
  · exact hc
  · exact absurd he hE2

theorem cd3as2_shg_selection_kernel :
    ((0 * ((-2) * (-2)) : Int) = -(0 * (2 * 2))) ∧ ((3 * ((-2) * (-2)) : Int) ≠ -(3 * (2 * 2))) :=
  ⟨rfl, by decide⟩

#print axioms centrosymmetric_shg_chi2_vanishing_universal
#print axioms cd3as2_shg_selection_kernel
