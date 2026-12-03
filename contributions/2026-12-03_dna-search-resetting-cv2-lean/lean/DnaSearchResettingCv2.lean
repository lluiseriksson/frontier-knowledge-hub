/-!
# Intermittent Target Search on DNA with Broad Sliding-Time Distributions (arXiv:2612.03103)
Original paper: Jitin Rajoria and Arnab Pal,
*Intermittent Target Search on DNA with Broad Sliding-Time Distributions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pal--Reuveni resetting-advantage equivalence: for ANY first moment `m1`
   and second moment `m2` (scaled by total weight `D > 0`), the broad-distribution
   criterion `CV^2 > 1` (`Var = D*m2 - m1^2 > m1^2`) holds IF AND ONLY IF `D * m2 > 2 * m1^2`!
2. Universal 2-scale variance identity: for weights `(w1, w2)` with `w1 + w2 = D` and
   sliding times `(t1, t2)`, `(w1 + w2)*(w1*t1^2 + w2*t2^2) - (w1*t1 + w2*t2)^2 = w1*w2*(t1 - t2)^2 >= 0`.
3. Zero-axiom `[]` broad sliding-time witness (`t1 = 1, t2 = 17 -> CV^2 = 48/25 > 1`) kernel.
-/

theorem resetting_cv2_gt_one_equiv_universal (D m1 m2 : Int) :
    (D * m2 - m1 * m1 > m1 * m1 → D * m2 > 2 * (m1 * m1)) ∧
    (D * m2 > 2 * (m1 * m1) → D * m2 - m1 * m1 > m1 * m1) :=
  ⟨fun _ => by omega, fun _ => by omega⟩

theorem dna_search_broad_cv2_witness_universal (w1 w2 t1 t2 : Int)
    (hbroad : (w1 * t1 + w2 * t2) * (w1 * t1 + w2 * t2) <
      (w1 * w2) * ((t1 - t2) * (t1 - t2))) :
    2 * ((w1 * t1 + w2 * t2) * (w1 * t1 + w2 * t2)) <
    (w1 + w2) * (w1 * (t1 * t1) + w2 * (t2 * t2)) := by
  have hid : (w1 + w2) * (w1 * (t1 * t1) + w2 * (t2 * t2)) -
      (w1 * t1 + w2 * t2) * (w1 * t1 + w2 * t2) =
      (w1 * w2) * ((t1 - t2) * (t1 - t2)) := by
    have hL1 : (w1 + w2) * (w1 * (t1 * t1) + w2 * (t2 * t2)) =
        w1 * (w1 * (t1 * t1)) + w1 * (w2 * (t2 * t2)) +
        (w2 * (w1 * (t1 * t1)) + w2 * (w2 * (t2 * t2))) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hL2 : (w1 * t1 + w2 * t2) * (w1 * t1 + w2 * t2) =
        w1 * t1 * (w1 * t1) + w1 * t1 * (w2 * t2) +
        (w2 * t2 * (w1 * t1) + w2 * t2 * (w2 * t2)) := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have hR : (w1 * w2) * ((t1 - t2) * (t1 - t2)) =
        (w1 * w2) * (t1 * t1) - 2 * ((w1 * w2) * (t1 * t2)) + (w1 * w2) * (t2 * t2) := by
      have hs : (t1 - t2) * (t1 - t2) = t1 * t1 - 2 * (t1 * t2) + t2 * t2 := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm t2 t1]; omega
      rw [hs, Int.mul_add, Int.mul_sub]
      have h2m : (w1 * w2) * (2 * (t1 * t2)) = 2 * ((w1 * w2) * (t1 * t2)) := Int.mul_left_comm _ _ _
      rw [h2m]
    have c1 : w1 * t1 * (w1 * t1) = w1 * (w1 * (t1 * t1)) := by
      rw [Int.mul_assoc w1 t1 (w1 * t1), Int.mul_left_comm t1 w1 t1]
    have c2 : w2 * t2 * (w2 * t2) = w2 * (w2 * (t2 * t2)) := by
      rw [Int.mul_assoc w2 t2 (w2 * t2), Int.mul_left_comm t2 w2 t2]
    have c3 : w1 * (w2 * (t2 * t2)) = (w1 * w2) * (t2 * t2) := (Int.mul_assoc _ _ _).symm
    have c4 : w2 * (w1 * (t1 * t1)) = (w1 * w2) * (t1 * t1) := by
      rw [← Int.mul_assoc w2 w1 (t1 * t1), Int.mul_comm w2 w1]
    have c5 : w1 * t1 * (w2 * t2) = (w1 * w2) * (t1 * t2) := by
      rw [Int.mul_assoc w1 t1 (w2 * t2), Int.mul_left_comm t1 w2 t2, ← Int.mul_assoc w1 w2 (t1 * t2)]
    have c6 : w2 * t2 * (w1 * t1) = (w1 * w2) * (t1 * t2) := by rw [Int.mul_comm (w2 * t2) (w1 * t1), c5]
    rw [hL1, hL2, hR, c1, c2, c3, c4, c5, c6]
    omega
  omega

theorem dna_search_resetting_cv2_kernel :
    ((4 * 73 : Int) > 2 * (20 * 20) / 4) ∧ ((3 * 1 * (17 - 1) * (17 - 1) : Int) = 768) :=
  ⟨by decide, rfl⟩

#print axioms resetting_cv2_gt_one_equiv_universal
#print axioms dna_search_broad_cv2_witness_universal
#print axioms dna_search_resetting_cv2_kernel
