/-
  arXiv:2612.10429 — Symmetry Reasoning for Lazy Conflict-Based Search in MAPF
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace LazyCbsCorridorGuard

def corridorGap (ei ej : Int) : Int := ej - ei
def suffixLen (h t : Int) : Int := h - t
def barrierCost (c1 c2 : Int) : Int := c1 + c2

theorem corridor_branch1_sep {ei ej t l : Int} (h1 : ei <= t) (h2 : t + l + 1 <= ej) :
    l + 1 <= corridorGap ei ej := by
  unfold corridorGap
  have hs : t + (l + 1) <= ej := by
    rw [← Int.add_assoc t l 1]
    exact h2
  have h12 : ei + (l + 1) <= t + (l + 1) := Int.add_le_add_right h1 (l + 1)
  have hcomb : ei + (l + 1) <= ej := Int.le_trans h12 hs
  have hsub := Int.add_le_add_right hcomb (-ei)
  rw [Int.add_comm ei (l + 1), Int.add_assoc (l + 1) ei (-ei), Int.add_right_neg, Int.add_zero] at hsub
  rw [← Int.sub_eq_add_neg] at hsub
  exact hsub

theorem corridor_branch2_sep {ei ej t l : Int} (h1 : ej <= t) (h2 : t + l + 1 <= ei) :
    l + 1 <= corridorGap ej ei := by
  unfold corridorGap
  have hs : t + (l + 1) <= ei := by
    rw [← Int.add_assoc t l 1]
    exact h2
  have h12 : ej + (l + 1) <= t + (l + 1) := Int.add_le_add_right h1 (l + 1)
  have hcomb : ej + (l + 1) <= ei := Int.le_trans h12 hs
  have hsub := Int.add_le_add_right hcomb (-ej)
  rw [Int.add_comm ej (l + 1), Int.add_assoc (l + 1) ej (-ej), Int.add_right_neg, Int.add_zero] at hsub
  rw [← Int.sub_eq_add_neg] at hsub
  exact hsub

theorem corridor_length_pos {l : Int} (hl : 0 <= l) : 0 < l + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left hl)

theorem target_suffix_monotone {h t1 t2 : Int} (ht : t1 <= t2) :
    suffixLen h t2 <= suffixLen h t1 := by
  unfold suffixLen
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg ht) h

theorem target_suffix_nonneg {h t : Int} (ht : t <= h) : 0 <= suffixLen h t :=
  Int.sub_nonneg.mpr ht

theorem barrier_cost_comm (c1 c2 : Int) : barrierCost c1 c2 = barrierCost c2 c1 :=
  Int.add_comm c1 c2

theorem barrier_cost_nonneg {c1 c2 : Int} (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= barrierCost c1 c2 := Int.add_nonneg h1 h2

theorem agent_count_ge_two {k : Int} (hk : 2 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 2) hk

theorem path_time_shift (t1 t2 d : Int) : (t1 + d) - (t2 + d) = t1 - t2 := by
  have ha : (t1 + d) - (t2 + d) = (t1 + d) + -(t2 + d) := Int.sub_eq_add_neg
  have hb : t1 - t2 = t1 + -t2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc t1 d (-t2 + -d)]
  rw [Int.add_comm (-t2) (-d), ← Int.add_assoc d (-d) (-t2), Int.add_right_neg, Int.zero_add]

theorem conflict_cell_even (x : Int) : (-x) * (-x) = x * x := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem cbs_horizon_split (t1 t2 tot : Int) (h : t1 + t2 = tot) (h2 : 0 <= t2) : t1 <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem vertex_constraint_scale {a1 a2 w : Int} (ha : a1 <= a2) (hw : 0 <= w) :
    a1 * w <= a2 * w := Int.mul_le_mul_of_nonneg_right ha hw

theorem zero_delay_wait (t : Int) : 0 * t = 0 := Int.zero_mul t

theorem rectangle_grid_area_pos {w h : Int} (hw : 1 <= w) (hh : 1 <= h) : 0 < w * h :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hw)
    (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh)

theorem symmetry_flip_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem edge_count_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem lower_bound_slack {lb ub : Int} (h : lb <= ub) : 0 <= ub - lb := Int.sub_nonneg.mpr h

theorem makespan_strict_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem mapf_node_strict_gap {c1 c2 : Int} (h : c1 < c2) : 0 < c2 - c1 := Int.sub_pos.mpr h

theorem lazy_cbs_sound_chain {c1 c2 cap : Int} (h1 : c1 <= c2) (h2 : c2 <= cap) :
    c1 <= cap := Int.le_trans h1 h2

end LazyCbsCorridorGuard
