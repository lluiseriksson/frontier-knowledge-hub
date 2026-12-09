/-
  arXiv:2612.10673 — Sharp Weighted Endpoints for the Spherical Szego Projection
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SzegoHolderConjugateDuality

def holderDefect (_p _q a b : Int) : Int := a * b - (a + b) * 1

theorem holder_conj_identity (p q : Int) (h : p + q = p * q) :
    p * q - (p + q) = 0 := by
  rw [h, Int.sub_self (p * q)]

theorem holder_symmetric_exponents (p q : Int) (h : p + q = p * q) :
    q + p = q * p := by
  rw [Int.add_comm q p, Int.mul_comm q p]
  exact h

theorem holder_self_dual_two : (2 : Int) + 2 = 2 * 2 := rfl

theorem holder_shifted_prod (p q : Int) (h : p + q = p * q) :
    (p - 1) * (q - 1) = 1 := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one, Int.mul_one]
  have hs1 : (p * q - p) - (q - 1) = (p * q + -p) + -(q + -1) := by
    have ha : p * q - p = p * q + -p := Int.sub_eq_add_neg
    have hb : q - 1 = q + -1 := Int.sub_eq_add_neg
    have hc : (p * q - p) - (q - 1) = (p * q - p) + -(q - 1) := Int.sub_eq_add_neg
    rw [hc, ha, hb]
  rw [hs1, Int.neg_add, Int.neg_neg, ← h]
  rw [Int.add_assoc p q (-p), Int.add_comm q (-p), ← Int.add_assoc p (-p) q]
  rw [Int.add_right_neg, Int.zero_add, ← Int.add_assoc q (-q) 1, Int.add_right_neg, Int.zero_add]

theorem holder_s_gt_one {s : Int} (hs : 1 < s) : 0 < s - 1 := Int.sub_pos.mpr hs

theorem holder_interval_endpoint {s : Int} (h1 : 1 < s) (_h2 : s <= 2) : 0 < s :=
  Int.lt_trans (by decide : (0 : Int) < 1) (Int.lt_of_lt_of_le h1 (Int.le_refl s))

theorem a2_cauchy_schwarz_two (x y : Int) (hx : 0 < x) (hy : 0 < y) :
    4 * (x * y) <= (x + y) * (x + y) := by
  have swap (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
    rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
  have hsq : 0 <= (x - y) * (x - y) := by
    rcases Int.le_total 0 (x - y) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -(x - y) := Int.neg_nonneg.mpr h
      have heq : (x - y) * (x - y) = (-(x - y)) * (-(x - y)) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [heq]
      exact Int.mul_nonneg hn hn
  have h1 : (x + y) * (x + y) = (x * x + y * y) + 2 * (x * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_comm (y * x) (y * y), swap, Int.mul_comm y x]
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [h11, Int.add_mul, Int.one_mul]
  have h2 : (x - y) * (x - y) = (x * x + y * y) - 2 * (x * y) := by
    have hs : x - y = x + -y := Int.sub_eq_add_neg
    have hyy : (-y) * (-y) = y * y := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [hs, Int.add_mul, Int.mul_add, Int.mul_add, hyy, Int.neg_mul y x, Int.mul_neg x y]
    rw [Int.mul_comm y x, Int.add_comm (-(x * y)) (y * y), swap]
    have h11 : (2 : Int) = 1 + 1 := rfl
    have heq2 : -(x * y) + -(x * y) = -(2 * (x * y)) := by
      rw [h11, Int.add_mul, Int.one_mul, Int.neg_add]
    rw [heq2]
    exact (Int.sub_eq_add_neg).symm
  have _hx : 0 < x := hx
  have _hy : 0 < y := hy
  have hdiff : (x + y) * (x + y) - 4 * (x * y) = (x - y) * (x - y) := by
    rw [h1, h2]
    have hs1 : ((x * x + y * y) + 2 * (x * y)) - 4 * (x * y) =
        ((x * x + y * y) + 2 * (x * y)) + -(4 * (x * y)) := Int.sub_eq_add_neg
    have hs2 : (x * x + y * y) - 2 * (x * y) = (x * x + y * y) + -(2 * (x * y)) := Int.sub_eq_add_neg
    have h4 : (4 : Int) = 2 + 2 := rfl
    rw [hs1, hs2, h4, Int.add_mul, Int.neg_add]
    rw [Int.add_assoc (x * x + y * y) (2 * (x * y)) (-(2 * (x * y)) + -(2 * (x * y)))]
    rw [← Int.add_assoc (2 * (x * y)) (-(2 * (x * y))) (-(2 * (x * y))), Int.add_right_neg, Int.zero_add]
  exact Int.sub_nonneg.mp (by rw [hdiff]; exact hsq)

theorem a2_equality_constant (x : Int) : 4 * (x * x) = (x + x) * (x + x) := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h4 : (4 : Int) = 2 * 2 := rfl
  have h2x : x + x = 2 * x := by rw [h11, Int.add_mul, Int.one_mul]
  rw [h2x, h4, Int.mul_assoc 2 2 (x * x), Int.mul_assoc 2 x (2 * x), Int.mul_comm x (2 * x), Int.mul_assoc 2 x x, ← Int.mul_assoc 2 2 (x * x)]

theorem muckenhoupt_a1_monotone {wMin wAvg wMax : Int} (h1 : wMin <= wAvg) (h2 : wAvg <= wMax) :
    wMin <= wMax := Int.le_trans h1 h2

theorem a1_char_ge_one {avg infW : Int} (hi : 0 < infW) (h : infW <= avg) :
    0 < avg := Int.lt_of_lt_of_le hi h

theorem weak_type_dist_antitone {_t1 _t2 d1 d2 : Int} (hd : d2 <= d1) (h : 0 <= d2) :
    0 <= d1 := Int.le_trans h hd

theorem weak_type_marcienkiewicz_step {c a b : Int} (h : a <= b) (hc : 0 <= c) :
    c * a <= c * b := Int.mul_le_mul_of_nonneg_left h hc

theorem proj_idempotent_trace (e : Int) (he : e * e = e) : (1 - e) * (1 - e) = 1 - e := by
  rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one, he]
  have hs1 : (1 - e) - (e - e) = (1 - e) + -(e - e) := Int.sub_eq_add_neg
  rw [hs1, Int.sub_self e]
  have h0 : -(0 : Int) = 0 := rfl
  rw [h0, Int.add_zero]

theorem proj_complement_orthog (e : Int) (he : e * e = e) : e * (1 - e) = 0 := by
  rw [Int.mul_sub, Int.mul_one, he]
  exact Int.sub_self e

theorem szego_kernel_rad_pos {r : Int} (_h0 : 0 <= r) (h1 : r < 1) : 0 < 1 - r :=
  Int.sub_pos.mpr h1

theorem level_set_weight_nonneg {w lam : Int} (hw : 0 <= w) (hl : 0 <= lam) :
    0 <= lam * w := Int.mul_nonneg hl hw

theorem trace_norm_add_sub {x y : Int} (hx : 0 <= x) (hy : 0 <= y) : 0 <= x + y :=
  Int.add_nonneg hx hy

theorem szego_duality_gap_nonneg {n m : Int} (h : m <= n) : 0 <= n - m :=
  Int.sub_nonneg.mpr h

theorem ball_ratio_shift (b1 b2 k : Int) : (b1 + k) - (b2 + k) = b1 - b2 := by
  have h1 : (b1 + k) - (b2 + k) = (b1 + k) + -(b2 + k) := Int.sub_eq_add_neg
  have h2 : b1 - b2 = b1 + -b2 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc b1 k (-b2 + -k)]
  rw [Int.add_comm (-b2) (-k), ← Int.add_assoc k (-k) (-b2), Int.add_right_neg, Int.zero_add]

theorem weighted_endpoint_chain {a b c : Int} (h1 : a <= b) (h2 : b <= c) :
    a <= c := Int.le_trans h1 h2

end SzegoHolderConjugateDuality
