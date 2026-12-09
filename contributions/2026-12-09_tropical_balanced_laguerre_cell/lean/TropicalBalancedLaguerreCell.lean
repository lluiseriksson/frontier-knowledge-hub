/-
  arXiv:2612.10751 — Tropical Balanced Metric Potentials & Laguerre Cell Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TropicalBalancedLaguerreCell

def costFn (a y v : Int) : Int := 2 * (a * y) + v
def envMin (c1 c2 : Int) : Int := min c1 c2
def cellExcess (c env : Int) : Int := c - env
def monomCount3Doubled (k : Int) : Int := (k + 2) * (k + 1) - (k - 1) * (k - 2)

private theorem sub_add_sub_two (a b c d : Int) :
    (a - b) + (c - d) = (a + c) - (b + d) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  rw [Int.add_assoc a (-b) (c + -d), Int.add_comm (-b) (c + -d)]
  rw [Int.add_assoc c (-d) (-b), ← Int.add_assoc a c (-d + -b), Int.add_comm (-d) (-b)]

theorem env_min_le_left (c1 c2 : Int) : envMin c1 c2 <= c1 := Int.min_le_left c1 c2

theorem env_min_le_right (c1 c2 : Int) : envMin c1 c2 <= c2 := Int.min_le_right c1 c2

theorem cell_excess_left_nonneg (c1 c2 : Int) : 0 <= cellExcess c1 (envMin c1 c2) :=
  Int.sub_nonneg.mpr (env_min_le_left c1 c2)

theorem cell_excess_right_nonneg (c1 c2 : Int) : 0 <= cellExcess c2 (envMin c1 c2) :=
  Int.sub_nonneg.mpr (env_min_le_right c1 c2)

theorem cell_excess_zero_of_min_left {c1 c2 : Int} (h : c1 <= c2) :
    cellExcess c1 (envMin c1 c2) = 0 := by
  unfold cellExcess envMin
  rw [Int.min_eq_left h, Int.sub_self]

theorem cell_excess_zero_of_min_right {c1 c2 : Int} (h : c2 <= c1) :
    cellExcess c2 (envMin c1 c2) = 0 := by
  unfold cellExcess envMin
  rw [Int.min_eq_right h, Int.sub_self]

theorem env_min_shift (c1 c2 d : Int) : envMin (c1 + d) (c2 + d) = envMin c1 c2 + d := by
  unfold envMin
  rcases Int.le_total c1 c2 with h | h
  · rw [Int.min_eq_left h, Int.min_eq_left (Int.add_le_add_right h d)]
  · rw [Int.min_eq_right h, Int.min_eq_right (Int.add_le_add_right h d)]

theorem cell_excess_shift_invariant (c env d : Int) :
    cellExcess (c + d) (env + d) = cellExcess c env := by
  unfold cellExcess
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_comm (-env) (-d)]
  rw [Int.add_assoc c d (-d + -env), ← Int.add_assoc d (-d) (-env), Int.add_right_neg, Int.zero_add]
  exact (Int.sub_eq_add_neg).symm

theorem env_min_comm (c1 c2 : Int) : envMin c1 c2 = envMin c2 c1 := Int.min_comm c1 c2

theorem env_min_idempotent (c : Int) : envMin c c = c := Int.min_self c

theorem laguerre_rearrangement_double {a b y yp va vb : Int}
    (hy : costFn a y va <= costFn b y vb)
    (hyp : costFn b yp vb <= costFn a yp va) :
    2 * ((a - b) * (y - yp)) <= 0 := by
  unfold costFn at hy hyp
  have hsum : (2 * (a * y) + va) + (2 * (b * yp) + vb) <= (2 * (b * y) + vb) + (2 * (a * yp) + va) :=
    Int.add_le_add hy hyp
  have hlhs : (2 * (a * y) + va) + (2 * (b * yp) + vb) = 2 * (a * y + b * yp) + (va + vb) := by
    rw [Int.mul_add 2 (a * y) (b * yp)]
    rw [Int.add_assoc (2 * (a * y)) va (2 * (b * yp) + vb), Int.add_comm va (2 * (b * yp) + vb)]
    rw [Int.add_assoc (2 * (b * yp)) vb va, ← Int.add_assoc (2 * (a * y)) (2 * (b * yp)) (vb + va)]
    rw [Int.add_comm vb va]
  have hrhs : (2 * (b * y) + vb) + (2 * (a * yp) + va) = 2 * (b * y + a * yp) + (va + vb) := by
    rw [Int.mul_add 2 (b * y) (a * yp)]
    rw [Int.add_assoc (2 * (b * y)) vb (2 * (a * yp) + va), Int.add_comm vb (2 * (a * yp) + va)]
    rw [Int.add_assoc (2 * (a * yp)) va vb, ← Int.add_assoc (2 * (b * y)) (2 * (a * yp)) (va + vb)]
  rw [hlhs, hrhs] at hsum
  have hsub : 2 * (a * y + b * yp) + (va + vb) - (va + vb) <= 2 * (b * y + a * yp) + (va + vb) - (va + vb) :=
    Int.sub_le_sub_right hsum (va + vb)
  rw [Int.add_sub_cancel, Int.add_sub_cancel] at hsub
  have hd : 2 * (a * y + b * yp) - 2 * (b * y + a * yp) <= 0 :=
    Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr hsub)
  have hid : 2 * ((a - b) * (y - yp)) = 2 * (a * y + b * yp) - 2 * (b * y + a * yp) := by
    rw [Int.sub_mul, Int.mul_sub a y yp, Int.mul_sub b y yp]
    have hb : (a * y - a * yp) - (b * y - b * yp) = (a * y + b * yp) - (a * yp + b * y) := by
      have s1 : a * y - a * yp = a * y + -(a * yp) := Int.sub_eq_add_neg
      have s2 : (a * y + -(a * yp)) - (b * y - b * yp) = (a * y + -(a * yp)) + -(b * y - b * yp) := Int.sub_eq_add_neg
      have s3 : b * yp - b * y = b * yp + -(b * y) := Int.sub_eq_add_neg
      rw [s1, s2, Int.neg_sub, s3]
      rw [Int.add_assoc (a * y) (-(a * yp)) (b * yp + -(b * y)), Int.add_comm (-(a * yp)) (b * yp + -(b * y))]
      rw [Int.add_assoc (b * yp) (-(b * y)) (-(a * yp)), ← Int.add_assoc (a * y) (b * yp) (-(b * y) + -(a * yp))]
      rw [Int.add_comm (-(b * y)) (-(a * yp)), ← Int.neg_add, ← Int.sub_eq_add_neg]
    rw [hb, Int.add_comm (a * yp) (b * y), Int.mul_sub 2 (a * y + b * yp) (b * y + a * yp)]
  rw [hid]
  exact hd

theorem laguerre_rearrangement {a b y yp va vb : Int}
    (hy : costFn a y va <= costFn b y vb)
    (hyp : costFn b yp vb <= costFn a yp va) :
    (a - b) * (y - yp) <= 0 := by
  have hd := laguerre_rearrangement_double hy hyp
  rcases Int.le_total ((a - b) * (y - yp)) 0 with h | h
  · exact h
  · have hpos : 0 <= 2 * ((a - b) * (y - yp)) := Int.mul_nonneg (by decide : (0 : Int) <= 2) h
    have heq : 2 * ((a - b) * (y - yp)) = 0 := Int.le_antisymm hd hpos
    rw [Int.two_mul] at heq
    have hle : (a - b) * (y - yp) <= (a - b) * (y - yp) + (a - b) * (y - yp) := Int.le_add_of_nonneg_right h
    rw [heq] at hle
    exact hle

theorem laguerre_equal_site_zero (a y yp : Int) : (a - a) * (y - yp) = 0 := by
  rw [Int.sub_self, Int.zero_mul]

theorem cost_fn_zero_weight (a v : Int) : costFn a 0 v = v := by
  unfold costFn
  rw [Int.mul_zero, Int.mul_zero, Int.zero_add]

theorem cost_fn_monotone_v {a y v1 v2 : Int} (h : v1 <= v2) :
    costFn a y v1 <= costFn a y v2 :=
  Int.add_le_add_left h (2 * (a * y))

theorem monom_count3_closed_form (k : Int) : monomCount3Doubled k = 6 * k := by
  unfold monomCount3Doubled
  have p1 : (k + 2) * (k + 1) = k * k + 3 * k + 2 := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.mul_comm 2 k]
    have h3 : (1 : Int) + 2 = 3 := rfl
    have h21 : (2 : Int) * 1 = 2 := rfl
    rw [← Int.add_assoc (k * k + k) (k * 2) (2 * 1), Int.add_assoc (k * k) k (k * 2)]
    have hk3 : k + k * 2 = 3 * k := by
      have h12 : (3 : Int) * k = k + 2 * k := by
        have hs : (1 : Int) + 2 = 3 := rfl
        rw [← hs, Int.add_mul, Int.one_mul]
      rw [h12, Int.mul_comm 2 k]
    rw [hk3, h21]
  have p2 : (k - 1) * (k - 2) = k * k - 3 * k + 2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul k, Int.one_mul 2]
    have d1 : k * k - 2 * k = k * k + -(2 * k) := Int.sub_eq_add_neg
    have d2 : k - 2 = k + -2 := Int.sub_eq_add_neg
    have d3 : (k * k + -(2 * k)) - (k + -2) = (k * k + -(2 * k)) + -(k + -2) := Int.sub_eq_add_neg
    rw [Int.mul_comm k 2, d1, d2, d3, Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc (k * k) (-(2 * k)) (-k + 2), ← Int.add_assoc (-(2 * k)) (-k) 2]
    rw [← Int.add_assoc (k * k) (-(2 * k) + -k) 2]
    have hk3n : -(2 * k) + -k = -(3 * k) := by
      have hn : -(2 * k) + -k = -(2 * k + k) := (Int.neg_add).symm
      have h21 : (3 : Int) * k = 2 * k + k := by
        have hs : (2 : Int) + 1 = 3 := rfl
        rw [← hs, Int.add_mul, Int.one_mul]
      rw [hn, ← h21]
    have hs3 : k * k + -(3 * k) = k * k - 3 * k := (Int.sub_eq_add_neg).symm
    rw [hk3n, hs3]
  rw [p1, p2]
  have hs : (k * k + 3 * k + 2) - (k * k - 3 * k + 2) = 3 * k + 3 * k := by
    have u1 : k * k - 3 * k = k * k + -(3 * k) := Int.sub_eq_add_neg
    rw [Int.sub_eq_add_neg, Int.neg_add, u1, Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc (k * k + 3 * k) 2 (-(k * k) + 3 * k + -2)]
    rw [Int.add_comm 2 (-(k * k) + 3 * k + -2), Int.add_assoc (-(k * k) + 3 * k) (-2) 2]
    rw [Int.add_left_neg, Int.add_zero]
    rw [Int.add_assoc (k * k) (3 * k) (-(k * k) + 3 * k), Int.add_comm (3 * k) (-(k * k) + 3 * k)]
    rw [Int.add_assoc (-(k * k)) (3 * k) (3 * k), ← Int.add_assoc (k * k) (-(k * k)) (3 * k + 3 * k)]
    rw [Int.add_right_neg, Int.zero_add]
  rw [hs, ← Int.add_mul]
  exact congrArg (· * k) (by decide : (3 : Int) + 3 = 6)

theorem monom_count3_pos {k : Int} (hk : 1 <= k) : 0 < monomCount3Doubled k := by
  rw [monom_count3_closed_form]
  exact Int.mul_pos (by decide : (0 : Int) < 6) (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk)

theorem monom_count3_monotone {k1 k2 : Int} (h : k1 <= k2) :
    monomCount3Doubled k1 <= monomCount3Doubled k2 := by
  rw [monom_count3_closed_form, monom_count3_closed_form]
  exact Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 6)

theorem monom_count3_zero : monomCount3Doubled 0 = 0 := by
  rw [monom_count3_closed_form, Int.mul_zero]

theorem monom_count3_unit : monomCount3Doubled 1 = 6 := rfl

end TropicalBalancedLaguerreCell
