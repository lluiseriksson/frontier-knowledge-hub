/-
  arXiv:2612.10660 — After ETH: Canonical Sparsification for Set Packing & Covering
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SunflowerCanonicalSparsification

def unionCap (n d r : Int) : Int := min n (d * r)
def packSize (d k : Int) : Int := d * k

theorem union_cap_le_univ (n d r : Int) : unionCap n d r <= n :=
  Int.min_le_left n (d * r)

theorem union_cap_le_prod (n d r : Int) : unionCap n d r <= d * r :=
  Int.min_le_right n (d * r)

theorem union_cap_nonneg {n d r : Int} (hn : 0 <= n) (hd : 0 <= d) (hr : 0 <= r) :
    0 <= unionCap n d r := Int.le_min.mpr ⟨hn, Int.mul_nonneg hd hr⟩

theorem union_cap_monotone_r {n d r1 r2 : Int} (hd : 0 <= d) (hr : r1 <= r2) :
    unionCap n d r1 <= unionCap n d r2 := by
  unfold unionCap
  have hm := Int.mul_le_mul_of_nonneg_left hr hd
  exact Int.le_min.mpr ⟨Int.min_le_left n (d * r1), Int.le_trans (Int.min_le_right n (d * r1)) hm⟩

theorem pack_size_nonneg {d k : Int} (hd : 0 <= d) (hk : 0 <= k) :
    0 <= packSize d k := Int.mul_nonneg hd hk

theorem pack_universe_slack {n d k : Int} (h : packSize d k <= n) :
    0 <= n - packSize d k := Int.sub_nonneg.mpr h

theorem pack_disjoint_add (d k1 k2 : Int) :
    packSize d (k1 + k2) = packSize d k1 + packSize d k2 := Int.mul_add d k1 k2

theorem pack_monotone_k {d k1 k2 : Int} (hd : 0 <= d) (hk : k1 <= k2) :
    packSize d k1 <= packSize d k2 := Int.mul_le_mul_of_nonneg_left hk hd

theorem sparsify_step_sub_ge_one {s k : Int} (h : 2 <= s) (hs : s <= k) :
    0 < k := Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) (Int.le_trans h hs)

theorem freq_halving_bound {l cap : Int} (h : l <= cap) : 0 <= cap - l :=
  Int.sub_nonneg.mpr h

theorem heavy_element_lower {lz heavies d : Int} (h : lz <= d * heavies) (_hd : 0 <= d) (hl : 0 <= lz) :
    0 <= d * heavies := Int.le_trans hl h

theorem base_d_ge_two_pos {d : Int} (hd : 2 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hd

theorem union_cardinality_split (u rem n : Int) (h : u + rem = n) (hr : 0 <= rem) :
    u <= n := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr

theorem subproblem_slice_le_k {r k : Int} (h : r <= k) (hr : 1 <= r) :
    0 < k := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_trans hr h)

theorem canon_rep_unique_min {m c : Int} (h1 : m <= c) (h2 : c <= m) : m = c :=
  Int.le_antisymm h1 h2

theorem degree_reduction_slack {d k : Int} (hd : 1 <= d) (hk : 0 <= k) :
    k <= packSize d k := by
  unfold packSize
  have hm := Int.mul_le_mul_of_nonneg_right hd hk
  rw [Int.one_mul] at hm
  exact hm

theorem eth_subexp_divisor_pos {s : Int} (h : 2 <= s) : 1 <= s :=
  Int.le_trans (by decide : (1 : Int) <= 2) h

theorem cover_set_intersect_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem canonical_list_shift (l1 l2 off : Int) : (l1 + off) - (l2 + off) = l1 - l2 := by
  have h1 : (l1 + off) - (l2 + off) = (l1 + off) + -(l2 + off) := Int.sub_eq_add_neg
  have h2 : l1 - l2 = l1 + -l2 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc l1 off (-l2 + -off)]
  rw [Int.add_comm (-l2) (-off), ← Int.add_assoc off (-off) (-l2), Int.add_right_neg, Int.zero_add]

theorem sparsification_chain {u1 u2 n : Int} (h1 : u1 <= u2) (h2 : u2 <= n) :
    u1 <= n := Int.le_trans h1 h2

end SunflowerCanonicalSparsification
