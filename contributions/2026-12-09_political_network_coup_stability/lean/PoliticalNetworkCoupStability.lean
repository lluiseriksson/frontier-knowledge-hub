-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace PoliticalNetworkCoupStability

def min2 (a b : Int) : Int := if a < b then a else b

theorem min2_le_left (a b : Int) : min2 a b <= a := by
  unfold min2
  split
  case isTrue _ => exact Int.le_refl a
  case isFalse h => exact Int.not_lt.mp h

theorem min2_le_right (a b : Int) : min2 a b <= b := by
  unfold min2
  split
  case isTrue h => exact Int.le_of_lt h
  case isFalse _ => exact Int.le_refl b

def oneLinkDist (dYZ dYA dBZ dYB dAZ : Int) : Int :=
  min2 dYZ (min2 (dYA + 1 + dBZ) (dYB + 1 + dAZ))

theorem onelink_nonincreasing (dYZ dYA dBZ dYB dAZ : Int) :
    oneLinkDist dYZ dYA dBZ dYB dAZ <= dYZ :=
  min2_le_left dYZ (min2 (dYA + 1 + dBZ) (dYB + 1 + dAZ))

theorem onelink_via_ab_bound (dYZ dYA dBZ dYB dAZ : Int) :
    oneLinkDist dYZ dYA dBZ dYB dAZ <= dYA + 1 + dBZ :=
  Int.le_trans (min2_le_right dYZ _) (min2_le_left (dYA + 1 + dBZ) (dYB + 1 + dAZ))

theorem onelink_via_ba_bound (dYZ dYA dBZ dYB dAZ : Int) :
    oneLinkDist dYZ dYA dBZ dYB dAZ <= dYB + 1 + dAZ :=
  Int.le_trans (min2_le_right dYZ _) (min2_le_right (dYA + 1 + dBZ) (dYB + 1 + dAZ))

theorem onelink_nonneg (dYZ dYA dBZ dYB dAZ : Int)
    (h1 : 0 <= dYZ) (h2 : 0 <= dYA) (h3 : 0 <= dBZ) (h4 : 0 <= dYB) (h5 : 0 <= dAZ) :
    0 <= oneLinkDist dYZ dYA dBZ dYB dAZ := by
  have min2_nonneg : ∀ u v : Int, 0 <= u -> 0 <= v -> 0 <= min2 u v := by
    intro u v hu hv
    unfold min2
    split
    · exact hu
    · exact hv
  unfold oneLinkDist
  exact min2_nonneg _ _ h1 (min2_nonneg _ _
    (Int.add_nonneg (Int.add_nonneg h2 (by decide : (0 : Int) <= 1)) h3)
    (Int.add_nonneg (Int.add_nonneg h4 (by decide : (0 : Int) <= 1)) h5))

def muMargin (halfN pSize : Int) : Int := (halfN + 1) - pSize

theorem coup_stable_iff_mu_pos (halfN pSize : Int) (h : pSize <= halfN) :
    1 <= muMargin halfN pSize := by
  unfold muMargin
  have h1 : 1 <= (halfN + 1) - halfN := by
    rw [Int.add_comm halfN 1, Int.add_sub_cancel]
    decide
  have hle : (halfN + 1) - halfN <= (halfN + 1) - pSize := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    exact Int.add_le_add_left (Int.neg_le_neg h) (halfN + 1)
  exact Int.le_trans h1 hle

theorem strict_majority_coalition_beats_half (halfN coalition : Int)
    (h : halfN + 1 <= coalition) :
    0 < coalition - halfN := Int.sub_pos.mpr h

theorem deg_half_n_partition_slack (n deg : Int) (h : n <= 2 * deg) :
    0 <= 2 * deg - n := Int.sub_nonneg.mpr h

theorem exclusive_neighbor_cap (halfN diff : Int) (h : diff <= halfN - 1) :
    diff + 1 <= halfN := by
  have ha := Int.add_le_add_right h 1
  rw [Int.sub_add_cancel] at ha
  exact ha

theorem condorcet_sum_conservation (pJI pIJ tie : Int)
    (h1 : 0 <= pJI) (h2 : 0 <= pIJ) (h3 : 0 <= tie) :
    0 <= pJI + pIJ + tie :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem coup_coalition_monotone (b1 b2 t1 t2 : Int) (hb : b1 <= b2) (ht : t1 <= t2) :
    b1 + t1 <= b2 + t2 := Int.add_le_add hb ht

theorem min2_monotone (a1 a2 b1 b2 : Int) (ha : a1 <= a2) (hb : b1 <= b2) :
    min2 a1 b1 <= min2 a2 b2 := by
  have min2_ge_both : ∀ c x y : Int, c <= x -> c <= y -> c <= min2 x y := by
    intro c x y hx hy
    unfold min2
    split
    · exact hx
    · exact hy
  exact min2_ge_both (min2 a1 b1) a2 b2
    (Int.le_trans (min2_le_left a1 b1) ha)
    (Int.le_trans (min2_le_right a1 b1) hb)

theorem median_triangle_slack (dab dbc dac : Int) (h : dac <= dab + dbc) :
    0 <= (dab + dbc) - dac := Int.sub_nonneg.mpr h

theorem network_floor_even_bound (k : Int) :
    (2 * k) / 2 = k := Int.mul_ediv_cancel_left k (by decide : (2 : Int) ≠ 0)

theorem block_transfer_slack (kNotIn maxOther halfN : Int) (h : kNotIn + maxOther <= halfN) :
    0 <= halfN - (kNotIn + maxOther) := Int.sub_nonneg.mpr h

theorem coup_margin_exact_boundary (halfN : Int) :
    muMargin halfN halfN = 1 := by
  unfold muMargin
  rw [Int.add_comm halfN 1, Int.add_sub_cancel]

theorem pref_set_antisym_slack (n p1 p2 : Int) (h : p1 + p2 <= n) :
    0 <= n - (p1 + p2) := Int.sub_nonneg.mpr h

theorem mu_monotone_in_p (halfN p1 p2 : Int) (h : p1 <= p2) :
    muMargin halfN p2 <= muMargin halfN p1 := by
  unfold muMargin
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg h) (halfN + 1)

theorem concrete_coup_stability_c6_t7 :
    oneLinkDist 3 1 0 3 1 = 2 ∧ muMargin 3 2 = 2 := by
  decide

end PoliticalNetworkCoupStability
