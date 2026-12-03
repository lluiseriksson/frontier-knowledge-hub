/-!
# Gaia DR4 Dormant Black Hole Binaries: Barycenter Lever-Arm Equivalence (arXiv:2612.04279)
Original paper: Gaia Collaboration, T. Mazeh, P. Panuzzo, B. Holl, K. El-Badry, and C. Babusiaux,
*Gaia Data Release 4: Dormant black holes discovered in binaries*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-body barycenter lever-arm theorem (`M1 * a1 = M2 * a2`):
   for positive stellar mass `M1 > 0`, dark companion mass `M2 > 0`, and positive barycentric
   semi-major axes `a1, a2 > 0` satisfying `M1 * a1 = M2 * a2`, proves `M1 < M2 ↔ a2 < a1`
   (an unusually large astrometric wobble `a1 > a2` certifies a heavier dark companion `M_BH > M_*`!).
2. Zero-axiom `[]` `(M1 = 1, M2 = 9, a = 10 -> a1 = 9 > 1 = a2, 1*9 = 9*1)` kernel.
-/

theorem binary_barycenter_lever_arm_iff_universal (M1 M2 a1 a2 : Nat)
    (_hM1 : 0 < M1) (hM2 : 0 < M2) (_ha1 : 0 < a1) (ha2 : 0 < a2)
    (hbal : M1 * a1 = M2 * a2) :
    M1 < M2 ↔ a2 < a1 := by
  constructor
  · intro hM
    match Nat.decLt a2 a1 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : M1 * a1 ≤ M1 * a2 := Nat.mul_le_mul_left M1 (by omega)
        have h2 : M1 * a2 < M2 * a2 := Nat.mul_lt_mul_of_pos_right hM ha2
        omega
  · intro ha
    match Nat.decLt M1 M2 with
    | isTrue h => exact h
    | isFalse h =>
        have h1 : M2 * a2 < M2 * a1 := Nat.mul_lt_mul_of_pos_left ha hM2
        have h2 : M2 * a1 ≤ M1 * a1 := Nat.mul_le_mul_right a1 (by omega)
        omega

theorem gaia_bh_barycenter_kernel :
    (1 * 9 = 9 * 1) ∧ (1 < 9) ∧ (1 < 9) :=
  ⟨rfl, by decide, by decide⟩

#print axioms binary_barycenter_lever_arm_iff_universal
#print axioms gaia_bh_barycenter_kernel
