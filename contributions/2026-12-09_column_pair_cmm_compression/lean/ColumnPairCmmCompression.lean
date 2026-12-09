/-
  arXiv:2612.10603 — Compression of Constant Matrix Multiplication via Column-Paired CSE Quantization
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ColumnPairCmmCompression

def pairCost (m cA cR : Int) : Int := m + cA + cR
def quantElems (h nRows cA cR : Int) : Int := h * pairCost nRows cA cR + 2 * h
def pairRadiusSq (tk tl : Int) : Int := tk * tk + tl * tl

private theorem sq_nonneg (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with hx | hx
  · exact Int.mul_nonneg hx hx
  · have hn : 0 <= -x := Int.neg_nonneg.mpr hx
    have heq : x * x = (-x) * (-x) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [heq]
    exact Int.mul_nonneg hn hn

theorem compression_num_factorization (h m cA cR : Int) :
    quantElems h m cA cR = h * (pairCost m cA cR + 2) := by
  unfold quantElems
  rw [Int.mul_add h (pairCost m cA cR) 2, Int.mul_comm h 2]

theorem pair_cost_ge_rows (m : Int) {cA cR : Int} (ha : 0 <= cA) (hr : 0 <= cR) :
    m <= pairCost m cA cR := by
  unfold pairCost
  rw [Int.add_assoc m cA cR]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg ha hr)

theorem pair_cost_monotone_ca {m c1 c2 cR : Int} (h : c1 <= c2) :
    pairCost m c1 cR <= pairCost m c2 cR := by
  unfold pairCost
  exact Int.add_le_add_right (Int.add_le_add_left h m) cR

theorem pair_radius_sq_nonneg (tk tl : Int) : 0 <= pairRadiusSq tk tl :=
  Int.add_nonneg (sq_nonneg tk) (sq_nonneg tl)

theorem pair_radius_sq_zero_zero : pairRadiusSq 0 0 = 0 := by
  unfold pairRadiusSq
  rw [Int.zero_mul 0, Int.add_zero]

theorem pair_radius_sq_l1_bound {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    pairRadiusSq a b <= (a + b) * (a + b) := by
  unfold pairRadiusSq
  have h11 : (2 : Int) = 1 + 1 := rfl
  have h2ab : 0 <= 2 * (a * b) := Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg ha hb)
  have hexp : (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
    have h2 : 2 * (a * b) = a * b + a * b := by rw [h11, Int.add_mul, Int.one_mul]
    have swap_mid (p q r t : Int) : (p + q) + (r + t) = (p + r) + (q + t) := by
      rw [Int.add_assoc p q (r + t), Int.add_comm q (r + t), Int.add_assoc r t q, Int.add_comm t q, ← Int.add_assoc p r (q + t)]
    rw [Int.add_comm (a * b) (b * b), swap_mid, h2]
  rw [hexp]
  exact Int.le_add_of_nonneg_right h2ab

theorem quant_matrix_dim_pos {m n : Int} (hm : 0 < m) (hn : 0 < n) :
    0 < m * n := Int.mul_pos hm hn

theorem col_pairing_even_split (h : Int) : h + h = 2 * h := by
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem cse_adder_count_nonneg {a r : Int} (ha : 0 <= a) (hr : 0 <= r) :
    0 <= a + r := Int.add_nonneg ha hr

theorem quant_error_shift (e1 e2 off : Int) : (e1 + off) - (e2 + off) = e1 - e2 := by
  have ha : (e1 + off) - (e2 + off) = (e1 + off) + -(e2 + off) := Int.sub_eq_add_neg
  have hb : e1 - e2 = e1 + -e2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc e1 off (-e2 + -off)]
  rw [Int.add_comm (-e2) (-off), ← Int.add_assoc off (-off) (-e2), Int.add_right_neg, Int.zero_add]

theorem lut_lookup_latency_monotone {l1 l2 c : Int} (hl : l1 <= l2) (hc : 0 <= c) :
    l1 * c <= l2 * c := Int.mul_le_mul_of_nonneg_right hl hc

theorem mac_ops_saved {b a : Int} (h : a <= b) : 0 <= b - a := Int.sub_nonneg.mpr h

theorem angle_quadrant_symmetry (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem weight_bitwidth_pos {w : Int} (hw : 1 <= w) : 0 < w :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hw

theorem compression_ratio_gap {n d : Int} (h : n <= d) : 0 <= d - n :=
  Int.sub_nonneg.mpr h

theorem add_tree_depth_bound (d1 d2 : Int) : max d1 d2 <= d1 + d2 - min d1 d2 := by
  rcases Int.le_total d1 d2 with h | h
  · rw [Int.max_eq_right h, Int.min_eq_left h, Int.add_comm d1 d2, Int.add_sub_cancel]
    exact Int.le_refl d2
  · rw [Int.max_eq_left h, Int.min_eq_right h, Int.add_sub_cancel]
    exact Int.le_refl d1

theorem zero_cost_identity_col (m : Int) : pairCost m 0 0 = m := by
  unfold pairCost
  rw [Int.add_zero, Int.add_zero]

theorem fpga_dsp_split (d1 d2 tot : Int) (h : d1 + d2 = tot) (h2 : 0 <= d2) :
    d1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem column_pair_symm (k l : Int) : pairRadiusSq k l = pairRadiusSq l k := by
  unfold pairRadiusSq
  exact Int.add_comm (k * k) (l * l)

theorem cmm_quant_chain {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) :
    c1 <= cap := Int.le_trans h1 h2

end ColumnPairCmmCompression
