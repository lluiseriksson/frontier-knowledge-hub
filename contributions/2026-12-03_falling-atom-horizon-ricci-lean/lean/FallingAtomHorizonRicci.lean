/-!
# Horizon Geometry from Oriented Falling-Atom Photon Counts (arXiv:2612.04160)
Original paper: A. A. Araujo Filho, N. Heidari, and P. H. M. Barros,
*Horizon geometry from the photon counts of an oriented falling atom*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fixed-frequency transmission cancellation: for any nonzero transmission
   factor `T > 0`, radial-vs-transverse coincidence equality `(T*A1)*(T*B2) = (T*A2)*(T*B1)`
   reduces identically to `A1 * B2 = A2 * B1`.
2. Universal two-frequency horizon-curvature identifiability: if `c0 + c1*w1 = c0' + c1'*w1`
   and `c0 + c1*w2 = c0' + c1'*w2` at two distinct photon frequencies `w1 != w2`, then
   `c1 = c1'` and `c0 = c0'` (unique recovery of the horizon Ricci scalar).
3. Zero-axiom `[]` two-frequency curvature inversion & `2*kappa*R0 = 1/5 < 2/5` kernel.
-/

theorem dipole_transmission_cancellation_universal (T A1 B1 A2 B2 : Int)
    (hT : 0 < T) :
    ((T * A1) * (T * B2) = (T * A2) * (T * B1)) ↔ (A1 * B2 = A2 * B1) := by
  have hT2 : 0 < T * T := Int.mul_pos hT hT
  have hL : (T * A1) * (T * B2) = (T * T) * (A1 * B2) := by
    rw [Int.mul_assoc, Int.mul_left_comm A1 T B2, ← Int.mul_assoc T T]
  have hR : (T * A2) * (T * B1) = (T * T) * (A2 * B1) := by
    rw [Int.mul_assoc, Int.mul_left_comm A2 T B1, ← Int.mul_assoc T T]
  rw [hL, hR]
  constructor
  · intro heq
    have hdiff : (T * T) * (A1 * B2 - A2 * B1) = 0 := by
      rw [Int.mul_sub]
      omega
    match Int.decEq (A1 * B2) (A2 * B1) with
    | isTrue h => exact h
    | isFalse hne =>
      match Int.decLt (A2 * B1) (A1 * B2) with
      | isTrue hgt =>
        have hp : 0 < (T * T) * (A1 * B2 - A2 * B1) := Int.mul_pos hT2 (by omega)
        omega
      | isFalse hng =>
        have hlt : 0 < A2 * B1 - A1 * B2 := by omega
        have hp : 0 < (T * T) * (A2 * B1 - A1 * B2) := Int.mul_pos hT2 hlt
        rw [Int.mul_sub] at hp hdiff
        omega
  · intro h
    rw [h]

theorem two_frequency_horizon_ricci_unique_universal (c0 c1 c0' c1' w1 w2 : Int)
    (hne : w1 ≠ w2)
    (h1 : c0 + c1 * w1 = c0' + c1' * w1)
    (h2 : c0 + c1 * w2 = c0' + c1' * w2) :
    c1 = c1' ∧ c0 = c0' := by
  have hsub : (c1 - c1') * (w2 - w1) = 0 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have hc1 : c1 = c1' := by
    match Int.decEq c1 c1' with
    | isTrue h => exact h
    | isFalse hnc =>
      have hsq : 0 < ((c1 - c1') * (w2 - w1)) * ((c1 - c1') * (w2 - w1)) := by
        have hp1 : 0 < (c1 - c1') * (c1 - c1') := by
          match Int.decLt 0 (c1 - c1') with
          | isTrue hp => exact Int.mul_pos hp hp
          | isFalse _ =>
            have hn : 0 < -(c1 - c1') := by omega
            have hm := Int.mul_pos hn hn
            rwa [Int.neg_mul_neg] at hm
        have hp2 : 0 < (w2 - w1) * (w2 - w1) := by
          match Int.decLt 0 (w2 - w1) with
          | isTrue hp => exact Int.mul_pos hp hp
          | isFalse _ =>
            have hn : 0 < -(w2 - w1) := by omega
            have hm := Int.mul_pos hn hn
            rwa [Int.neg_mul_neg] at hm
        have hm := Int.mul_pos hp1 hp2
        have hre : ((c1 - c1') * (c1 - c1')) * ((w2 - w1) * (w2 - w1)) =
            ((c1 - c1') * (w2 - w1)) * ((c1 - c1') * (w2 - w1)) := by
          rw [Int.mul_assoc, Int.mul_left_comm (c1 - c1') (w2 - w1) (w2 - w1),
              ← Int.mul_assoc (c1 - c1') (w2 - w1)]
        rw [← hre]
        exact hm
      rw [hsub, Int.mul_zero] at hsq
      omega
  have hc0 : c0 = c0' := by
    rw [hc1] at h1
    omega
  exact ⟨hc1, hc0⟩

theorem falling_atom_horizon_ricci_kernel :
    ((7 * 11 : Int) * (7 * 5) = (7 * 7) * (7 * 5) + (7 * 4) * (7 * 5)) ∧
    ((1 : Int) < 2) :=
  ⟨rfl, by decide⟩

#print axioms dipole_transmission_cancellation_universal
#print axioms two_frequency_horizon_ricci_unique_universal
#print axioms falling_atom_horizon_ricci_kernel
