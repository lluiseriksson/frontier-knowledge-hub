/-
  BrownianKdvSpatialCov (arXiv:2612.10307)
  Zero-dependency Init-only constructive formalization of the KdV Brownian
  boundary spatial covariance kernel K(x,y) = (x+y)/(x^2+xy+y^2), diagonal
  singularity scaling 2/(3x), quadratic positivity x^2+xy+y^2 > 0, and
  Fokas UTM cube-root cyclotomic polynomial algebraic identities.
-/

namespace BrownianKdvSpatialCov

def kDenom (x y : Int) : Int := x * x + x * y + y * y
def kNum (x y : Int) : Int := x + y

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem k_num_symm (x y : Int) : kNum x y = kNum y x :=
  Int.add_comm x y

theorem k_denom_symm (x y : Int) : kDenom x y = kDenom y x := by
  dsimp [kDenom]
  rw [Int.add_assoc (x * x) (x * y) (y * y), Int.add_comm (x * x) (x * y + y * y),
      Int.add_comm (x * y) (y * y), Int.mul_comm x y]

theorem k_denom_diag (x : Int) : kDenom x x = 3 * (x * x) := by
  dsimp [kDenom]
  have h1 : x * x = 1 * (x * x) := (Int.one_mul (x * x)).symm
  have h2 : x * x + x * x + x * x = 1 * (x * x) + 1 * (x * x) + 1 * (x * x) := by
    rw [← h1]
  rw [h2, ← Int.add_mul, ← Int.add_mul]
  have h3 : (1 : Int) + 1 + 1 = 3 := by decide
  rw [h3]

theorem k_num_diag (x : Int) : kNum x x = 2 * x := by
  dsimp [kNum]
  exact (Int.two_mul x).symm

theorem k_diag_cross_prod (x : Int) :
    (kNum x x) * (3 * x) = 2 * (3 * (x * x)) := by
  rw [k_num_diag, Int.mul_assoc 2 x (3 * x), Int.mul_left_comm x 3 x, ← Int.mul_assoc]

theorem k_denom_pos_of_pos (x y : Int) (hx : 0 < x) (hy : 0 < y) :
    0 < kDenom x y := by
  dsimp [kDenom]
  exact Int.add_pos (Int.add_pos (Int.mul_pos hx hx) (Int.mul_pos hx hy)) (Int.mul_pos hy hy)

theorem k_denom_double_identity (x y : Int) :
    2 * kDenom x y = x * x + y * y + (x + y) * (x + y) := by
  dsimp [kDenom]
  have hs1 : 2 * (x * x + x * y + y * y) = (x * x + x * y + y * y) + (x * x + x * y + y * y) :=
    Int.two_mul (x * x + x * y + y * y)
  have hs2 : (x + y) * (x + y) = x * x + x * y + (x * y + y * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]
  rw [hs1, hs2]
  have swap4 : ∀ (p q r s : Int), (p + q) + (r + s) = (p + r) + (q + s) := by
    intro p q r s
    rw [Int.add_assoc p q (r + s), Int.add_comm q (r + s), Int.add_assoc r s q,
        ← Int.add_assoc p r (s + q), Int.add_comm s q]
  have hs : ∀ (A B C : Int), (A + B + C) + (A + B + C) = A + C + (A + B + (B + C)) := by
    intro A B C
    have hh : (A + (B + C)) + (C + (A + B)) = (A + B + C) + (A + B + C) := by
      rw [← Int.add_assoc A B C, Int.add_comm C (A + B)]
    rw [← hh, swap4 A (B + C) C (A + B), Int.add_comm (B + C) (A + B)]
  exact hs (x * x) (x * y) (y * y)

theorem k_denom_nonneg (x y : Int) :
    0 <= kDenom x y := by
  have hd : 0 <= 2 * kDenom x y := by
    rw [k_denom_double_identity]
    exact Int.add_nonneg (Int.add_nonneg (sq_nonneg x) (sq_nonneg y)) (sq_nonneg (x + y))
  exact Int.nonneg_of_mul_nonneg_right hd (by decide)

theorem k_denom_ge_3xy (x y : Int) :
    3 * (x * y) <= kDenom x y := by
  have hsq : 0 <= (x - y) * (x - y) := sq_nonneg (x - y)
  have hexp : (x - y) * (x - y) = kDenom x y - 3 * (x * y) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
    dsimp [kDenom]
    have sa : ∀ (a b c : Int), (a - c) - (c - b) = (a + c + b) - 3 * c := by
      intro a b c
      have p1 : a - c = a + -c := Int.sub_eq_add_neg
      have p2 : c - b = c + -b := Int.sub_eq_add_neg
      have p3 : (a - c) - (c - b) = (a - c) + -(c - b) := Int.sub_eq_add_neg
      have p4 : (a + c + b) - 3 * c = (a + c + b) + -(3 * c) := Int.sub_eq_add_neg
      have h3 : 3 * c = c + (c + c) := by
        have ha : (3 : Int) = 1 + 2 := by decide
        rw [ha, Int.add_mul, Int.one_mul, Int.two_mul]
      rw [p3, p1, p2, Int.neg_add, Int.neg_neg, p4, h3, Int.neg_add, Int.neg_add]
      have hl : (a + -c) + (-c + b) = (a + b) + (-c + -c) := by
        rw [Int.add_assoc a (-c) (-c + b), ← Int.add_assoc (-c) (-c) b,
            Int.add_comm (-c + -c) b, ← Int.add_assoc a b (-c + -c)]
      have hr : (a + c + b) + (-c + (-c + -c)) = (a + b) + (-c + -c) := by
        rw [Int.add_assoc a c b, Int.add_comm c b, ← Int.add_assoc a b c,
            Int.add_assoc (a + b) c (-c + (-c + -c)),
            ← Int.add_assoc c (-c) (-c + -c), Int.add_right_neg, Int.zero_add]
      rw [hl, hr]
    exact sa (x * x) (y * y) (x * y)
  rw [hexp] at hsq
  exact Int.sub_nonneg.mp hsq

theorem k_num_nonneg (x y : Int) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= kNum x y :=
  Int.add_nonneg hx hy

theorem k_scale_num (c x y : Int) :
    kNum (c * x) (c * y) = c * kNum x y := by
  dsimp [kNum]
  rw [← Int.mul_add]

theorem k_scale_denom (c x y : Int) :
    kDenom (c * x) (c * y) = (c * c) * kDenom x y := by
  dsimp [kDenom]
  have p1 : (c * x) * (c * x) = (c * c) * (x * x) := by
    rw [Int.mul_assoc, Int.mul_left_comm x c x, ← Int.mul_assoc]
  have p2 : (c * x) * (c * y) = (c * c) * (x * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm x c y, ← Int.mul_assoc]
  have p3 : (c * y) * (c * y) = (c * c) * (y * y) := by
    rw [Int.mul_assoc, Int.mul_left_comm y c y, ← Int.mul_assoc]
  rw [p1, p2, p3, ← Int.mul_add, ← Int.mul_add]

theorem cyclotomic_alpha2_id (a1 a2 : Int) (h : 1 + a1 + a2 = 0) :
    a2 = -(1 + a1) := by
  have hb := Int.add_le_add_right (Int.le_of_eq h) (-(1 + a1))
  have hc := Int.add_le_add_right (Int.le_of_eq h.symm) (-(1 + a1))
  rw [Int.add_comm (1 + a1) a2, Int.add_assoc a2 (1 + a1) (-(1 + a1)),
      Int.add_right_neg, Int.add_zero, Int.zero_add] at hb hc
  exact Int.le_antisymm hb hc

theorem cyclotomic_norm_1_eq : (1 : Int) + (-1) + 0 = 0 := by decide

theorem utm_cube_symm (a : Int) (ha : a * a * a = 1) :
    a * a * a - 1 = 0 := by
  rw [ha, Int.sub_self]

theorem time_scale_third_pow (c t : Int) :
    (c * t) * (c * t) * (c * t) = (c * c * c) * (t * t * t) := by
  have h1 : (c * t) * (c * t) = (c * c) * (t * t) := by
    rw [Int.mul_assoc, Int.mul_left_comm t c t, ← Int.mul_assoc]
  rw [h1, Int.mul_assoc (c * c) (t * t) (c * t), Int.mul_left_comm (t * t) c t,
      ← Int.mul_assoc (c * c) c ((t * t) * t), Int.mul_assoc t t t]

theorem renorm_ratio_identity : (2 : Int) * 9 = 3 * 6 := by decide

theorem concrete_kernel_1_2 : kNum 1 2 = 3 ∧ kDenom 1 2 = 7 := by
  constructor <;> decide

theorem k_cs_gap_diag_exact (x : Int) :
    ((x - x) * (x - x)) * (4 * (x * x) + 7 * (x * x) + 4 * (x * x)) = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

end BrownianKdvSpatialCov
