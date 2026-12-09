/-
  arXiv:2612.10684 — Assemble from Motifs: MILP Instance Generation via Agentic Refinement
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MilpMotifDagCover

def indepPair (xu xv : Int) : Int := xu + xv
def coverObj (y1 y2 y3 : Int) : Int := y1 + 2 * y2 + y3

theorem indep_edge_feasible {xu xv : Int} (h : indepPair xu xv <= 1) (hv : 0 <= xv) :
    xu <= 1 := Int.le_trans (Int.le_add_of_nonneg_right hv) h

theorem indep_prod_zero {xu xv : Int} (hx : xu = 0 \/ xv = 0) :
    xu * xv = 0 := by
  rcases hx with h1 | h2
  · rw [h1, Int.zero_mul]
  · rw [h2, Int.mul_zero]

theorem indep_edge_complement {xu xv : Int} (h : xu + xv <= 1) :
    xu <= 1 - xv := by
  have hs : 1 - xv = 1 + -xv := Int.sub_eq_add_neg
  have h1 := Int.add_le_add_right h (-xv)
  rw [Int.add_assoc xu xv (-xv), Int.add_right_neg, Int.add_zero] at h1
  rw [hs]
  exact h1

theorem indep_sum_le_verts {x1 x2 x3 : Int} (h1 : x1 <= 1) (h2 : x2 <= 1) (h3 : x3 <= 1) :
    x1 + x2 + x3 <= 3 :=
  Int.add_le_add (Int.add_le_add h1 h2) h3

theorem set_cover_ge_one {y1 y2 : Int} (h : 1 <= y1 + y2) (hz : y2 = 0) :
    1 <= y1 := by
  rw [hz, Int.add_zero] at h
  exact h

theorem set_cover_monotone {y1 y2 y3 z1 z2 z3 : Int}
    (h1 : y1 <= z1) (h2 : y2 <= z2) (h3 : y3 <= z3) :
    coverObj y1 y2 y3 <= coverObj z1 z2 z3 := by
  unfold coverObj
  have hm := Int.mul_le_mul_of_nonneg_left h2 (by decide : (0 : Int) <= 2)
  exact Int.add_le_add (Int.add_le_add h1 hm) h3

theorem cover_obj_nonneg {y1 y2 y3 : Int} (h1 : 0 <= y1) (h2 : 0 <= y2) (h3 : 0 <= y3) :
    0 <= coverObj y1 y2 y3 := by
  unfold coverObj
  exact Int.add_nonneg (Int.add_nonneg h1 (Int.mul_nonneg (by decide : (0 : Int) <= 2) h2)) h3

theorem cover_obj_ge_first {y1 y2 y3 : Int} (h2 : 0 <= y2) (h3 : 0 <= y3) :
    y1 <= coverObj y1 y2 y3 := by
  unfold coverObj
  rw [Int.add_assoc]
  exact Int.le_add_of_nonneg_right (Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) h2) h3)

theorem dag_topo_trans {u v w : Int} (h1 : u < v) (h2 : v < w) : u < w :=
  Int.lt_trans h1 h2

theorem dag_topo_step_gap {u v : Int} (h : u < v) : 0 < v - u :=
  Int.sub_pos.mpr h

theorem motif_deg_nonneg {d : Int} (h : 0 <= d) : 0 <= d := h

theorem motif_card_split (a b tot : Int) (h : a + b = tot) :
    tot - a = b := by
  rw [← h, Int.add_comm a b, Int.add_sub_cancel]

theorem lp_relax_gap_nonneg {zLp zIp : Int} (h : zLp <= zIp) : 0 <= zIp - zLp :=
  Int.sub_nonneg.mpr h

theorem branch_bound_prune {lb best : Int} (h1 : best < lb) : best <= lb :=
  Int.le_of_lt h1

theorem unit_weight_sum_add (w1 w2 s : Int) : (w1 + w2) + s = w1 + (w2 + s) :=
  Int.add_assoc w1 w2 s

theorem binary_box_nonneg {x : Int} (_h : 0 <= x) : x <= x + 1 :=
  Int.le_add_of_nonneg_right (by decide : (0 : Int) <= 1)

theorem clique_ineq_drop {c1 c2 : Int} (h1 : c1 + c2 <= 1) (h2 : 0 <= c1) :
    c2 <= 1 := Int.le_trans (Int.le_add_of_nonneg_left h2) h1

theorem knapsack_cap_slack {w cap : Int} (h : w <= cap) : 0 <= cap - w :=
  Int.sub_nonneg.mpr h

theorem agentic_refine_drop {v0 v1 d : Int} (h : v1 + d = v0) (hd : 0 <= d) :
    v1 <= v0 := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hd

theorem milp_duality_chain {z1 z2 u : Int} (h1 : z1 <= z2) (h2 : z2 <= u) :
    z1 <= u := Int.le_trans h1 h2

end MilpMotifDagCover
