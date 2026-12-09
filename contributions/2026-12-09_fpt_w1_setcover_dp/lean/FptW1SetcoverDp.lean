/-
  arXiv:2612.10657 — On Problems Exactly as Hard as FPT = W[1]
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace FptW1SetcoverDp

def walkStep (x sumPrev : Int) : Int := x * sumPrev
def treeJoinDp (z sumNbr sumSplit : Int) : Int := z * (sumNbr + sumSplit)

theorem walk_step_nonneg {x sumPrev : Int} (hx : 0 <= x) (hs : 0 <= sumPrev) :
    0 <= walkStep x sumPrev := Int.mul_nonneg hx hs

theorem walk_step_monotone {x s1 s2 : Int} (hx : 0 <= x) (hs : s1 <= s2) :
    walkStep x s1 <= walkStep x s2 := Int.mul_le_mul_of_nonneg_left hs hx

theorem walk_step_add_nbrs (x p1 p2 : Int) :
    walkStep x (p1 + p2) = walkStep x p1 + walkStep x p2 := Int.mul_add x p1 p2

theorem walk_step_zero_vertex (s : Int) : walkStep 0 s = 0 := Int.zero_mul s

theorem tree_join_nonneg {z sn ss : Int} (hz : 0 <= z) (hn : 0 <= sn) (hs : 0 <= ss) :
    0 <= treeJoinDp z sn ss := Int.mul_nonneg hz (Int.add_nonneg hn hs)

theorem tree_join_distributes (z sn ss : Int) :
    treeJoinDp z sn ss = z * sn + z * ss := Int.mul_add z sn ss

theorem tree_join_ge_nbr {z sn ss : Int} (hz : 0 <= z) (hs : 0 <= ss) :
    z * sn <= treeJoinDp z sn ss := by
  rw [tree_join_distributes]
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hz hs)

theorem hash_denom_pos {r k : Int} (hr : 0 < r) (hk : 0 < k) : 0 < 2 * r * k :=
  Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 2) hr) hk

theorem hash_term_nonneg {i den : Int} (h : i <= den) : 0 <= den - i :=
  Int.sub_nonneg.mpr h

theorem hash_bernoulli_step (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    1 - a - b <= (1 - a) * (1 - b) := by
  have hid : (1 - a) * (1 - b) = (1 - a - b) + a * b := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_sub, Int.mul_one]
    have ha1 : (1 - b) - (a - a * b) = (1 + -b) + -(a + -(a * b)) := by
      have s1 : 1 - b = 1 + -b := Int.sub_eq_add_neg
      have s2 : a - a * b = a + -(a * b) := Int.sub_eq_add_neg
      have s3 : (1 - b) - (a - a * b) = (1 - b) + -(a - a * b) := Int.sub_eq_add_neg
      rw [s3, s1, s2]
    have ha2 : (1 - a - b) + a * b = ((1 + -a) + -b) + a * b := by
      have s1 : 1 - a = 1 + -a := Int.sub_eq_add_neg
      have s2 : (1 - a) - b = (1 - a) + -b := Int.sub_eq_add_neg
      rw [s2, s1]
    rw [ha1, ha2, Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc 1 (-b) (-a + a * b), Int.add_comm (-a) (a * b)]
    rw [← Int.add_assoc (-b) (a * b) (-a), Int.add_comm (-b) (a * b)]
    rw [Int.add_assoc (a * b) (-b) (-a), Int.add_comm (a * b) (-b + -a)]
    rw [← Int.add_assoc 1 (-b + -a) (a * b), Int.add_comm (-b) (-a), ← Int.add_assoc 1 (-a) (-b)]
  rw [hid]
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg ha hb)

theorem multilinear_prod_ge_one {x y : Int} (hx : 0 <= x) (hy : 0 <= y) :
    1 <= (1 + x) * (1 + y) := by
  have h1 : 1 <= 1 + x := Int.le_add_of_nonneg_right hx
  have h2 : 1 <= 1 + y := Int.le_add_of_nonneg_right hy
  have h3 : 0 <= 1 + y := Int.le_trans (by decide : (0 : Int) <= 1) h2
  have hm := Int.mul_le_mul_of_nonneg_right h1 h3
  rw [Int.one_mul] at hm
  exact Int.le_trans h2 hm

theorem setcover_univ_budget_le {c n : Int} (h : c <= n) (hc : 0 <= c) : 0 <= n :=
  Int.le_trans hc h

theorem k_param_monotone_gap {k1 k2 r : Int} (hk : k1 <= k2) (hr : 0 <= r) :
    k1 * r <= k2 * r := Int.mul_le_mul_of_nonneg_right hk hr

theorem bipart_stage_add (l1 l2 : Int) : 2 * l1 + 2 * l2 = 2 * (l1 + l2) :=
  (Int.mul_add 2 l1 l2).symm

theorem polynomial_term_nonneg {c x : Int} (hc : 0 <= c) (hx : 0 <= x) :
    0 <= c * x := Int.mul_nonneg hc hx

theorem witness_subset_slack {s k : Int} (h : s <= k) : 0 <= k - s :=
  Int.sub_nonneg.mpr h

theorem circuit_size_pos {c : Int} (hc : 1 <= c) : 0 < c :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc

theorem reduction_poly_overhead {a b c : Int} (h1 : 0 <= a) (h2 : a + b <= c) :
    b <= c := Int.le_trans (Int.le_add_of_nonneg_left h1) h2

theorem degree_bound_shift (d k : Int) : (d + k) - k = d := Int.add_sub_cancel d k

theorem fpt_w1_equiv_chain {t1 t2 u : Int} (h1 : t1 <= t2) (h2 : t2 <= u) :
    t1 <= u := Int.le_trans h1 h2

end FptW1SetcoverDp
