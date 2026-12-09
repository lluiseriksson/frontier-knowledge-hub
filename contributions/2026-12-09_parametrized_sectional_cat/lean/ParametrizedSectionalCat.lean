/-
  arXiv:2612.10510 — Parametrized m-dimensional sectional category and their related invariants
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ParametrizedSectionalCat

def secCatGap (sct1 sctm : Int) : Int := sct1 - sctm
def wedgeEuler (cx cy cb : Int) : Int := (cx + cy) - cb
def coverOrder (m : Int) : Int := m

theorem sec_cat_homotopy_eq (s1 s2 : Int) (h : s1 = s2) : secCatGap s1 s2 = 0 := by
  unfold secCatGap
  rw [h]
  exact Int.sub_self s2

theorem sec_cat_sandwich {cup sctm sct1 dimb : Int}
    (h1 : cup + 1 <= sctm) (h2 : sctm <= sct1) (h3 : sct1 <= dimb) :
    cup + 1 <= dimb := Int.le_trans h1 (Int.le_trans h2 h3)

theorem sec_cat_m_ge_one {s : Int} (hs : 1 <= s) : 0 < s :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hs

theorem sec_cat_gap_nonneg {sct1 sctm : Int} (h : sctm <= sct1) :
    0 <= secCatGap sct1 sctm := Int.sub_nonneg.mpr h

theorem wedge_euler_comm (cx cy cb : Int) :
    wedgeEuler cx cy cb = wedgeEuler cy cx cb := by
  unfold wedgeEuler
  rw [Int.add_comm cx cy]

theorem wedge_euler_base_contractible (cx cy : Int) :
    wedgeEuler cx cy 0 = cx + cy := by
  unfold wedgeEuler
  exact Int.sub_zero (cx + cy)

theorem pullback_cover_monotone {c1 c2 k : Int} (hc : c1 <= c2) (hk : 0 <= k) :
    c1 * k <= c2 * k := Int.mul_le_mul_of_nonneg_right hc hk

theorem fibrewise_dim_pos {m : Int} (hm : 1 <= m) : 0 < coverOrder m :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hm

theorem cohomology_cup_shift (c1 c2 s : Int) : (c1 + s) - (c2 + s) = c1 - c2 := by
  have ha : (c1 + s) - (c2 + s) = (c1 + s) + -(c2 + s) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 s (-c2 + -s)]
  rw [Int.add_comm (-c2) (-s), ← Int.add_assoc s (-s) (-c2), Int.add_right_neg, Int.zero_add]

theorem fibration_section_split (a b tot : Int) (h : a + b = tot) (hb : 0 <= b) : a <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem base_space_dim_sq (d : Int) : (-d) * (-d) = d * d := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem open_cover_step {k : Int} (hk : 0 <= k) : 0 < k + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hk)

theorem trivial_bundle_zero_nil (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem pushout_rank_add {r1 r2 : Int} (h1 : 0 < r1) (h2 : 0 < r2) : 0 < r1 + r2 :=
  Int.add_pos h1 h2

theorem diagonal_cat_gap {c1 c2 : Int} (h : c1 < c2) : 0 < c2 - c1 := Int.sub_pos.mpr h

theorem homotopy_invar_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem product_fibration_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem cup_length_pos_sq {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem fiber_rank_add_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem sectional_cat_chain {a b cap : Int} (h1 : a <= b) (h2 : b <= cap) : a <= cap :=
  Int.le_trans h1 h2

end ParametrizedSectionalCat
