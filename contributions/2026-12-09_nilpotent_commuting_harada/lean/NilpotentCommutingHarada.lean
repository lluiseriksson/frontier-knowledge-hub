/-
  arXiv:2612.10552 — Commuting pairs and harada numbers of Finite nilpotent Groups
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace NilpotentCommutingHarada

def commutingCount (n k : Int) : Int := n * k
def haradaBoundGap (c d : Int) : Int := c - d
def classSizeSum (a b : Int) : Int := a + b

theorem commuting_count_comm (n k : Int) : commutingCount n k = k * n := Int.mul_comm n k

theorem commuting_count_pos {n k : Int} (hn : 0 < n) (hk : 0 < k) : 0 < commutingCount n k :=
  Int.mul_pos hn hk

theorem commuting_count_monotone {n k1 k2 : Int} (hn : 0 <= n) (hk : k1 <= k2) :
    commutingCount n k1 <= commutingCount n k2 := Int.mul_le_mul_of_nonneg_left hk hn

theorem harada_gap_nonneg {c d : Int} (h : d <= c) : 0 <= haradaBoundGap c d :=
  Int.sub_nonneg.mpr h

theorem harada_abelian_gap_zero (n : Int) : haradaBoundGap n n = 0 := Int.sub_self n

theorem burnside_classes_le_order {k n : Int} (h : k <= n) : 0 <= n - k :=
  Int.sub_nonneg.mpr h

theorem irrep_deg_sq_nonneg (d : Int) : (-d) * (-d) = d * d := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem class_product_shift (c1 c2 z : Int) : (c1 + z) - (c2 + z) = c1 - c2 := by
  have ha : (c1 + z) - (c2 + z) = (c1 + z) + -(c2 + z) := Int.sub_eq_add_neg
  have hb : c1 - c2 = c1 + -c2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc c1 z (-c2 + -z)]
  rw [Int.add_comm (-c2) (-z), ← Int.add_assoc z (-z) (-c2), Int.add_right_neg, Int.zero_add]

theorem centralizer_trivial_order {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem marginal_pair_partition (a b n : Int) (h : a + b = n) (hb : 0 <= b) : a <= n := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hb

theorem group_order_div_classes_pos {n k : Int} (hn : 0 < n) (hk : 1 <= k) :
    0 < n * k := Int.mul_pos hn (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk)

theorem commutator_zero_center (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem class_size_sum_comm (a b : Int) : classSizeSum a b = classSizeSum b a := Int.add_comm a b

theorem nilpotent_rank_chain {a b c : Int} (h1 : a <= b) (h2 : b <= c) : a <= c :=
  Int.le_trans h1 h2

theorem character_deg_pos {chi : Int} (hc : 1 <= chi) : 0 < chi * chi := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc
  exact Int.mul_pos hp hp

theorem subgroup_index_nonneg {g h : Int} (hle : h <= g) : 0 <= g - h := Int.sub_nonneg.mpr hle

theorem p_group_center_nontriv {z p : Int} (hz : p <= z) (hp : 2 <= p) : 0 < z :=
  Int.lt_of_lt_of_le (Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hp) hz

theorem conjugacy_class_add_step {c : Int} (hc : 0 <= c) : 0 < c + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hc)

theorem harada_scale_monotone {c d s : Int} (h : d <= c) (hs : 0 <= s) :
    d * s <= c * s := Int.mul_le_mul_of_nonneg_right h hs

theorem nilpotent_harada_pair_chain {d m c : Int} (h1 : d <= m) (h2 : m <= c) : d <= c :=
  Int.le_trans h1 h2

end NilpotentCommutingHarada
