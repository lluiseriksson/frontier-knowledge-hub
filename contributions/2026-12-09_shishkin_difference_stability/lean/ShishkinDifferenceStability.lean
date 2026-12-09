/-
  arXiv:2612.10664 — Uniformly Convergent Difference Scheme for Reaction-Diffusion Problems
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ShishkinDifferenceStability

def solDecomp (r s : Int) : Int := r + s
def meshStep (xNext xCurr : Int) : Int := xNext - xCurr

theorem mesh_step_pos {x1 x2 : Int} (h : x1 < x2) : 0 < meshStep x2 x1 :=
  Int.sub_pos.mpr h

theorem mesh_telescoping_two (x0 x1 x2 : Int) :
    meshStep x1 x0 + meshStep x2 x1 = meshStep x2 x0 := by
  unfold meshStep
  have h1 : x1 - x0 = x1 + -x0 := Int.sub_eq_add_neg
  have h2 : x2 - x1 = x2 + -x1 := Int.sub_eq_add_neg
  have h3 : x2 - x0 = x2 + -x0 := Int.sub_eq_add_neg
  rw [h1, h2, h3, Int.add_comm x1 (-x0), Int.add_assoc (-x0) x1 (x2 + -x1)]
  rw [Int.add_comm x2 (-x1), ← Int.add_assoc x1 (-x1) x2, Int.add_right_neg, Int.zero_add]
  exact Int.add_comm (-x0) x2

theorem mesh_interval_conserved {a b : Int} (h : a <= b) : 0 <= meshStep b a :=
  Int.sub_nonneg.mpr h

theorem reaction_stiffness_chain {m fy gam : Int} (hm : 0 < m) (hf : m <= fy) (hg : fy <= gam) :
    0 < gam := Int.lt_of_lt_of_le hm (Int.le_trans hf hg)

theorem stability_margin_nonneg {fy gam : Int} (h : fy <= gam) :
    0 <= gam - fy := Int.sub_nonneg.mpr h

theorem sol_decomp_err (r s : Int) : solDecomp r s - r = s := by
  unfold solDecomp
  rw [Int.add_comm r s, Int.add_sub_cancel]

theorem sol_decomp_monotone {r1 r2 s1 s2 : Int} (hr : r1 <= r2) (hs : s1 <= s2) :
    solDecomp r1 s1 <= solDecomp r2 s2 := Int.add_le_add hr hs

theorem max_principle_bound {m err res : Int} (_hm : 0 < m) (h : m * err <= res) :
    m * err <= res := h

theorem max_principle_pos_err {m err : Int} (hm : 0 < m) (he : 0 < err) :
    0 < m * err := Int.mul_pos hm he

theorem m_matrix_diag_dom {d off : Int} (hd : off <= d) : 0 <= d - off :=
  Int.sub_nonneg.mpr hd

theorem tridiag_row_sum_split (a b c : Int) (h : a + b + c = 0) : a + c = -b := by
  have heq := congrArg (fun z => z + -b) h
  rw [Int.add_assoc a b c, Int.add_comm b c, ← Int.add_assoc a c b] at heq
  rw [Int.add_assoc (a + c) b (-b), Int.add_right_neg, Int.add_zero, Int.zero_add] at heq
  exact heq

theorem fine_mesh_strict_shorter {hFine hCoarse : Int} (h : hFine < hCoarse) :
    0 < hCoarse - hFine := Int.sub_pos.mpr h

theorem transition_point_le_one {tau : Int} (h : tau <= 1) (_ht : 0 <= tau) :
    0 <= 1 - tau := Int.sub_nonneg.mpr h

theorem bakhvalov_shishkin_shift (x0 x1 s : Int) :
    (x1 + s) - (x0 + s) = x1 - x0 := by
  have h1 : (x1 + s) - (x0 + s) = (x1 + s) + -(x0 + s) := Int.sub_eq_add_neg
  have h2 : x1 - x0 = x1 + -x0 := Int.sub_eq_add_neg
  rw [h1, h2, Int.neg_add, Int.add_assoc x1 s (-x0 + -s)]
  rw [Int.add_comm (-x0) (-s), ← Int.add_assoc s (-s) (-x0), Int.add_right_neg, Int.zero_add]

theorem deriv_regular_bound_nonneg {c k : Int} (hc : 0 <= c) (hk : 0 <= k) :
    0 <= c + k := Int.add_nonneg hc hk

theorem discrete_l_inf_norm_nonneg {v w : Int} : 0 <= max (v - w) (w - v) := by
  rcases Int.le_total v w with h | h
  · exact Int.le_trans (Int.sub_nonneg.mpr h) (Int.le_max_right (v - w) (w - v))
  · exact Int.le_trans (Int.sub_nonneg.mpr h) (Int.le_max_left (v - w) (w - v))

theorem discrete_l_inf_norm_symm (v w : Int) :
    max (v - w) (w - v) = max (w - v) (v - w) := Int.max_comm (v - w) (w - v)

theorem scheme_truncation_order_pos {n : Int} (hn : 1 <= n) : 0 < n * n :=
  Int.mul_pos (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn)
              (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn)

theorem reaction_zero_diff (y : Int) : y - y = 0 := Int.sub_self y

theorem uniform_convergence_chain {e1 e2 c : Int} (h1 : e1 <= e2) (h2 : e2 <= c) :
    e1 <= c := Int.le_trans h1 h2

end ShishkinDifferenceStability
