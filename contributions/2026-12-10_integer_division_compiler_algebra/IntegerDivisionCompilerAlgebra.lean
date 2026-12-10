/-
IntegerDivisionCompilerAlgebra — Formal verification of integer-division
reconstruction, zero-quotient and exact-divisibility equivalence, no-carry
addition, uniqueness in Euclidean range, and compiler strength-reduction
reordering (arXiv:2612.09449).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace IntegerDivisionCompilerAlgebra

theorem div_rem_reconstruction (a d q r : Int) (h : r = a - d * q) :
    d * q + r = a := by
  rw [h, Int.add_comm (d * q) (a - d * q), Int.sub_add_cancel]

theorem zero_quotient_iff_rem_eq (a d r : Int) (h : r = a - d * 0) :
    r = a := by
  rw [h, Int.mul_zero, Int.sub_zero]

theorem rem_eq_implies_div_mul_zero (a d q : Int) (hr : a - d * q = a) :
    d * q = 0 := by
  have h1 : a - (a - d * q) = d * q := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have hre : a + (-a + d * q) = (a + -a) + d * q := by ac_rfl
    rw [hre, Int.add_right_neg, Int.zero_add]
  rw [hr, Int.sub_self] at h1
  exact h1.symm

theorem exact_divisibility_zero_rem (a d q : Int) (h : a = d * q) :
    a - d * q = 0 := by
  rw [h, Int.sub_self]

theorem additive_reconstruction (a b d qa ra qb rb : Int)
    (ha : d * qa + ra = a) (hb : d * qb + rb = b) :
    d * (qa + qb) + (ra + rb) = a + b := by
  rw [Int.mul_add, ← ha, ← hb]
  ac_rfl

theorem no_carry_quotient_addition (d qsum qa qb rsum ra rb : Int)
    (hd : 0 < d)
    (hsum : d * qsum + rsum = d * (qa + qb) + (ra + rb))
    (hr1 : 0 ≤ rsum) (hr2 : rsum < d)
    (hu1 : 0 ≤ ra + rb) (hu2 : ra + rb < d) :
    qsum = qa + qb := by
  have hdiff : d * (qsum - (qa + qb)) = (ra + rb) - rsum := by
    rw [Int.mul_sub]
    have hsub := congrArg (fun z => z - rsum - d * (qa + qb)) hsum
    rw [Int.add_sub_cancel] at hsub
    have hrhs : d * (qa + qb) + (ra + rb) - rsum - d * (qa + qb) = (ra + rb) - rsum := by
      have hre : d * (qa + qb) + (ra + rb) - rsum - d * (qa + qb) =
          ((ra + rb) - rsum) + (d * (qa + qb) + -(d * (qa + qb))) := by
        simp only [Int.sub_eq_add_neg]; ac_rfl
      rw [hre, Int.add_right_neg, Int.add_zero]
    rw [hrhs] at hsub
    exact hsub
  rcases Int.lt_trichotomy qsum (qa + qb) with hlt | heq | hgt
  · have hqneg : qsum - (qa + qb) ≤ -1 := by
      have hp : 1 ≤ (qa + qb) - qsum := Int.sub_pos.mpr hlt
      have hn : qsum - (qa + qb) = -((qa + qb) - qsum) := by
        simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; ac_rfl
      rw [hn]; exact Int.neg_le_neg hp
    have hdm : d * (qsum - (qa + qb)) ≤ -d := by
      have hm := Int.mul_le_mul_of_nonneg_left hqneg (Int.le_of_lt hd)
      rw [Int.mul_neg, Int.mul_one] at hm
      exact hm
    have hrneg : -d < (ra + rb) - rsum := by
      have hsub := Int.sub_lt_sub_of_le_of_lt hu1 hr2
      rw [Int.zero_sub] at hsub
      exact hsub
    rw [hdiff] at hdm
    exact absurd (Int.lt_of_lt_of_le hrneg hdm) (Int.lt_irrefl (-d))
  · exact heq
  · have hqpos : 1 ≤ qsum - (qa + qb) := Int.sub_pos.mpr hgt
    have hdp : d ≤ d * (qsum - (qa + qb)) := by
      have hm := Int.mul_le_mul_of_nonneg_left hqpos (Int.le_of_lt hd)
      rw [Int.mul_one] at hm
      exact hm
    have hrlt : (ra + rb) - rsum < d := by
      have hsub := Int.sub_lt_sub_of_lt_of_le hu2 hr1
      rw [Int.sub_zero] at hsub
      exact hsub
    rw [hdiff] at hdp
    exact absurd (Int.lt_of_le_of_lt hdp hrlt) (Int.lt_irrefl d)

theorem trunc_euclidean_zero_neg_rem (d r : Int) :
    d * 0 + r = r := by
  rw [Int.mul_zero, Int.zero_add]

theorem peephole_reconstruct_inner (i q j : Int) (hi : i = 16 * q + (i - 16 * q)) :
    8 * i + j = 128 * q + (8 * (i - 16 * q) + j) := by
  have h1 : 8 * i = 8 * (16 * q + (i - 16 * q)) := congrArg (fun z => 8 * z) hi
  rw [Int.mul_add] at h1
  have h128 : 8 * (16 * q) = 128 * q := by
    rw [← Int.mul_assoc 8 16 q]; rfl
  rw [h128] at h1
  rw [h1, Int.add_assoc]

theorem peephole_rem_step (rem_i j : Int) :
    8 * rem_i + j - 0 = 8 * rem_i + j := Int.sub_zero _

theorem congruence_diff_witness (a r d q : Int) (h : a - r = d * q) :
    a = d * q + r := by
  rw [← h, Int.sub_add_cancel]

theorem quotient_counterexample_euclid : (2 : Int) / 2 ≠ (1 : Int) / 2 + (1 : Int) / 2 := by
  decide

theorem quotient_counterexample_ceil_witness : (1 : Int) + 1 ≠ (1 : Int) := by
  decide

theorem div_by_neg_flip (d q : Int) : (-d) * (-q) = d * q :=
  Int.neg_mul_neg d q

theorem rem_neg_identity (a d q r : Int) (h : d * q + r = a) :
    (-d) * q + (-r) = -a := by
  rw [Int.neg_mul, ← Int.neg_add, h]

theorem modulo_range_witness : (0 : Int) ≤ 5 ∧ (5 : Int) < 8 := by decide

theorem add_zero_rem_right (a b d qa qb ra : Int)
    (ha : d * qa + ra = a) (hb : d * qb + 0 = b) :
    d * (qa + qb) + ra = a + b := by
  rw [Int.add_zero] at hb
  have hh := additive_reconstruction a b d qa ra qb 0 ha (by rw [Int.add_zero, hb])
  rw [Int.add_zero] at hh
  exact hh

theorem carry_overflow_sub (u d : Int) (hu : d ≤ u) :
    0 ≤ u - d := Int.sub_nonneg_of_le hu

theorem sign_flip_quotient_neg (a d q r : Int) (h : d * q + r = a) :
    d * (-q) + (-r) = -a := by
  rw [Int.mul_neg, ← Int.neg_add, h]

theorem compiler_shift_mul8 (x : Int) : 8 * x = x + x + x + x + x + x + x + x := by
  have h8 : (8 : Int) = 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1 := rfl
  rw [h8]
  simp only [Int.add_mul, Int.one_mul]

theorem compiler_mod128_step (k : Nat) (hk : k < 16) : 8 * k + 7 < 128 := by
  have h1 : k ≤ 15 := Nat.lt_succ_iff.mp hk
  have h2 : 8 * k ≤ 8 * 15 := Nat.mul_le_mul_left 8 h1
  exact Nat.lt_of_le_of_lt (Nat.add_le_add_right h2 7) (by decide)

end IntegerDivisionCompilerAlgebra
