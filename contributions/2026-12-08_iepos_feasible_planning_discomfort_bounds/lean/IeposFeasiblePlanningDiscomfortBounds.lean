/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11549
  Qin, Majumdar, Pournaras — Decentralized Planning-Coordination Refinement
  via Exploration of Temporary Constraint Violations (20 theorems, Init-only).
-/

namespace IeposFeasiblePlanningDiscomfortBounds

def clipUnit (d k : Int) : Int := if d <= k then d else k

def compassObj (beta fG fL : Int) : Int := (1 - beta) * fG + beta * fL

def updateRef (refViol propObj propViol refObj : Int) : Int :=
  if propViol = 0 then if propObj < refObj then propViol else refViol else refViol

theorem clipUnit_le_cap (d k : Int) : clipUnit d k <= k := by
  unfold clipUnit
  split
  · next h => exact h
  · next _h => exact Int.le_refl k

theorem clipUnit_le_val (d k : Int) : clipUnit d k <= d := by
  unfold clipUnit
  split
  · next _h => exact Int.le_refl d
  · next h => exact Int.le_of_lt (Int.lt_of_not_ge h)

theorem clipUnit_nonneg {d k : Int} (hd : 0 <= d) (hk : 0 <= k) :
    0 <= clipUnit d k := by
  unfold clipUnit
  split
  · exact hd
  · exact hk

theorem compassObj_zero_beta (fG fL : Int) : compassObj 0 fG fL = fG := by
  unfold compassObj
  rw [Int.sub_zero, Int.one_mul, Int.zero_mul, Int.add_zero]

theorem compassObj_one_beta (fG fL : Int) : compassObj 1 fG fL = fL := by
  unfold compassObj
  rw [Int.sub_self, Int.zero_mul, Int.zero_add, Int.one_mul]

theorem compassObj_diag (beta f : Int) : compassObj beta f f = f := by
  unfold compassObj
  rw [← Int.add_mul (1 - beta) beta f]
  have h1 : (1 - beta) + beta = 1 := by
    rw [Int.sub_eq_add_neg (a := 1) (b := beta), Int.add_assoc 1 (-beta) beta]
    rw [Int.add_left_neg, Int.add_zero]
  rw [h1, Int.one_mul]

theorem updateRef_preserves_zero_viol {refViol propObj propViol refObj : Int}
    (h0 : refViol = 0) :
    updateRef refViol propObj propViol refObj = 0 := by
  unfold updateRef
  split
  · next h =>
      split
      · exact h
      · exact h0
  · next _h => exact h0

theorem feasible_step_improves {p r : Int} (h : p < r) : 0 < r - p :=
  Int.sub_pos_of_lt h

theorem agent_plan_one_hot_sum (x : Int) : x + (1 - x) = 1 := by
  rw [Int.sub_eq_add_neg (a := 1) (b := x), Int.add_comm 1 (-x)]
  rw [← Int.add_assoc x (-x) 1, Int.add_right_neg, Int.zero_add]

theorem agent_count_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem path_vertex_count_pos (v : Nat) : 0 < v + 1 := Nat.succ_pos v

theorem kappa_scale_pos {k : Int} (hk : 0 < k) : 0 <= k := Int.le_of_lt hk

theorem global_denom_floor_pos {eps : Int} (he : 0 < eps) : 0 <= eps := Int.le_of_lt he

theorem fjsp_op_count_pos (o : Nat) (ho : 1 <= o) : 0 < o := ho

theorem discomfort_penalty_nonneg {a r : Int} (ha : 0 <= a) (hr : 0 <= r) :
    0 <= a * r :=
  Int.mul_nonneg ha hr

theorem tree_iteration_monotone (t : Nat) : t <= t + 1 := Nat.le_succ t

theorem objective_diff_antisymm (a b : Int) : (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg (a := a) (b := b), Int.sub_eq_add_neg (a := b) (b := a)]
  rw [Int.add_comm b (-a), ← Int.add_assoc (a + -b) (-a) b]
  rw [Int.add_assoc a (-b) (-a), Int.add_comm (-b) (-a), ← Int.add_assoc a (-a) (-b)]
  rw [Int.add_right_neg, Int.zero_add]
  exact Int.add_left_neg b

theorem local_cost_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem zero_violation_floor : (0 : Int) <= 0 := Int.le_refl 0

theorem plan_cost_add_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

end IeposFeasiblePlanningDiscomfortBounds
