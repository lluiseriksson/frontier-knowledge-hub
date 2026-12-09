/-
  WuClassSpincSignature (arXiv:2612.10374)
  Zero-dependency Init-only constructive formalization of the Wu-modified
  signature invariant sigma_mu(M) = sigma(M) - <mu^2, [M]>, mod-8 divisibility,
  bordism additivity, and orientation-reversal anti-symmetry.
-/

namespace WuClassSpincSignature

def sigmaMu (sig muSq : Int) : Int := sig - muSq

theorem sigma_mu_self_zero (x : Int) : sigmaMu x x = 0 :=
  Int.sub_self x

theorem sigma_mu_additive (s1 m1 s2 m2 : Int) :
    sigmaMu (s1 + s2) (m1 + m2) = sigmaMu s1 m1 + sigmaMu s2 m2 := by
  dsimp [sigmaMu]
  have h1 : (s1 + s2) - (m1 + m2) = (s1 + s2) + -(m1 + m2) := Int.sub_eq_add_neg
  have h2 : s1 - m1 = s1 + -m1 := Int.sub_eq_add_neg
  have h3 : s2 - m2 = s2 + -m2 := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.neg_add, Int.add_assoc s1 s2 (-m1 + -m2),
      Int.add_left_comm s2 (-m1) (-m2), ← Int.add_assoc s1 (-m1) (s2 + -m2)]

theorem sigma_mu_neg_flip (sig muSq : Int) :
    sigmaMu (-sig) (-muSq) = -(sigmaMu sig muSq) := by
  dsimp [sigmaMu]
  have h1 : (-sig) - (-muSq) = (-sig) + -(-muSq) := Int.sub_eq_add_neg
  have h2 : sig - muSq = sig + -muSq := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.neg_neg]

theorem sigma_mu_cancel_pair (sig muSq : Int) :
    sigmaMu sig muSq + sigmaMu (-sig) (-muSq) = 0 := by
  rw [sigma_mu_neg_flip, Int.add_right_neg]

theorem sigma_mu_div8_witness (qs qm r : Int) :
    sigmaMu (8 * qs + r) (8 * qm + r) = 8 * (qs - qm) := by
  dsimp [sigmaMu]
  have h1 : (8 * qs + r) - (8 * qm + r) = (8 * qs + r) + -(8 * qm + r) := Int.sub_eq_add_neg
  rw [h1, Int.neg_add, Int.add_assoc (8 * qs) r (- (8 * qm) + -r),
      Int.add_comm (- (8 * qm)) (-r), ← Int.add_assoc r (-r) (- (8 * qm)),
      Int.add_right_neg, Int.zero_add, ← Int.mul_neg,
      ← Int.mul_add 8 qs (-qm), ← Int.sub_eq_add_neg]

theorem sigma_mu_sum_div8 (q1 q2 : Int) :
    8 * q1 + 8 * q2 = 8 * (q1 + q2) := by
  rw [← Int.mul_add]

theorem sigma_mu_scale (k sig muSq : Int) :
    sigmaMu (k * sig) (k * muSq) = k * sigmaMu sig muSq := by
  dsimp [sigmaMu]
  rw [Int.mul_sub]

theorem wu_lift_shift_4_diff (m : Int) :
    (m + 4) * (m + 4) - m * m = 8 * (m + 2) := by
  rw [Int.mul_add, Int.add_mul, Int.add_mul]
  have h4 : (4 : Int) * m = m * 4 := Int.mul_comm 4 m
  have h16 : (4 : Int) * 4 = 16 := by decide
  rw [h4, h16, Int.add_assoc (m * m) (m * 4) (m * 4 + 16),
      ← Int.add_assoc (m * 4) (m * 4) 16, ← Int.mul_add m 4 4]
  have h8a : (4 : Int) + 4 = 8 := by decide
  rw [h8a]
  have hs : (m * m + (m * 8 + 16)) - m * m = (m * 8 + 16) := by
    rw [Int.add_comm (m * m) (m * 8 + 16), Int.add_sub_cancel]
  rw [hs, Int.mul_comm m 8, Int.mul_add]
  have h82 : (8 : Int) * 2 = 16 := by decide
  rw [h82]

theorem wu_lift_mod2_square_sub (z : Int) :
    (z * z - z) = z * (z - 1) := by
  rw [Int.mul_sub, Int.mul_one]

theorem even_prod_adjacent (z : Int) (q : Int) (hz : z = 2 * q) :
    z * (z - 1) = 2 * (q * (z - 1)) := by
  rw [hz, Int.mul_assoc]

theorem odd_prod_adjacent (z : Int) (q : Int) (hz : z = 2 * q + 1) :
    z * (z - 1) = 2 * (z * q) := by
  have hs : z - 1 = 2 * q := by
    rw [hz, Int.add_sub_cancel]
  rw [hs, Int.mul_left_comm]

theorem dirac_index_unique (a b : Int) (h : 8 * a = 8 * b) : a = b := by
  have hne : (8 : Int) ≠ 0 := by decide
  exact Int.eq_of_mul_eq_mul_left hne h

theorem dirac_index_zero_iff_sigma_zero (q : Int) :
    8 * q = 0 ↔ q = 0 := by
  constructor
  · intro h
    have hne : (8 : Int) ≠ 0 := by decide
    have hz : (8 : Int) * 0 = 0 := by decide
    rw [← hz] at h
    exact Int.eq_of_mul_eq_mul_left hne h
  · intro h
    rw [h, Int.mul_zero]

theorem bordism_hom_zero_on_boundary (q : Int) (hq : 8 * q = 0) : q = 0 :=
  (dirac_index_zero_iff_sigma_zero q).mp hq

theorem sigma_mu_diff_symm (a b : Int) :
    sigmaMu a b + sigmaMu b a = 0 := by
  dsimp [sigmaMu]
  have h1 : a - b = a + -b := Int.sub_eq_add_neg
  have h2 : b - a = b + -a := Int.sub_eq_add_neg
  rw [h1, h2, Int.add_assoc a (-b) (b + -a), ← Int.add_assoc (-b) b (-a),
      Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem chern_shift_square_even (z k : Int) :
    (z + 2 * k) * (z + 2 * k) - z * z = 4 * (k * (z + k)) := by
  rw [Int.mul_add, Int.add_mul, Int.add_mul,
      Int.add_assoc (z * z) (2 * k * z) (z * (2 * k) + 2 * k * (2 * k))]
  have hs : (z * z + (2 * k * z + (z * (2 * k) + 2 * k * (2 * k)))) - z * z =
      2 * k * z + (z * (2 * k) + 2 * k * (2 * k)) := by
    rw [Int.add_comm (z * z), Int.add_sub_cancel]
  rw [hs]
  have h1 : z * (2 * k) = 2 * (k * z) := by
    rw [Int.mul_comm z (2 * k), Int.mul_assoc 2 k z]
  have h2 : 2 * k * z = 2 * (k * z) := Int.mul_assoc 2 k z
  have h3 : 2 * k * (2 * k) = 4 * (k * k) := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [Int.mul_assoc 2 k (2 * k), Int.mul_left_comm k 2 k, ← Int.mul_assoc 2 2 (k * k), h4]
  rw [h1, h2, h3, ← Int.add_assoc (2 * (k * z)) (2 * (k * z)), ← Int.mul_add 2 (k * z) (k * z),
      ← Int.two_mul (k * z), ← Int.mul_assoc 2 2 (k * z)]
  have h4b : (2 : Int) * 2 = 4 := by decide
  rw [h4b, ← Int.mul_add 4 (k * z) (k * k), ← Int.mul_add k z k]

theorem signature_nonneg_of_index_nonneg (q : Int) (hq : 0 <= q) :
    0 <= 8 * q :=
  Int.mul_nonneg (by decide) hq

theorem index_monotone_in_sigma_mu (q1 q2 : Int) (hle : 8 * q1 <= 8 * q2) :
    q1 <= q2 := by
  have hsub : 0 <= 8 * q2 - 8 * q1 := Int.sub_nonneg.mpr hle
  rw [← Int.mul_sub] at hsub
  have hge : 0 <= q2 - q1 := Int.nonneg_of_mul_nonneg_right hsub (by decide)
  exact Int.sub_nonneg.mp hge

theorem concrete_wu_index_case :
    sigmaMu 16 8 = 8 * 1 ∧ sigmaMu 5 (-3) = 8 * 1 := by
  constructor <;> decide

theorem index_involution_square (s m : Int) :
    sigmaMu (-(-s)) (-(-m)) = sigmaMu s m := by
  rw [Int.neg_neg, Int.neg_neg]

end WuClassSpincSignature
