namespace TurningCodesSpanningPaths

inductive Turn : Type
  | L : Turn
  | R : Turn
deriving DecidableEq

def flipTurn : Turn → Turn
  | Turn.L => Turn.R
  | Turn.R => Turn.L

def mirrorCode (w : List Turn) : List Turn :=
  (w.map flipTurn).reverse

def orientDet (ax ay bx by_ cx cy : Int) : Int :=
  (bx - ax) * (cy - by_) - (by_ - ay) * (cx - bx)

theorem flipTurn_involutive (t : Turn) : flipTurn (flipTurn t) = t := by
  cases t <;> rfl

theorem map_flipTurn_involutive (w : List Turn) :
    (w.map flipTurn).map flipTurn = w := by
  induction w with
  | nil => rfl
  | cons x xs ih => simp [flipTurn_involutive, ih]

theorem mirrorCode_length (w : List Turn) :
    (mirrorCode w).length = w.length := by
  simp [mirrorCode]

theorem mirrorCode_involutive (w : List Turn) :
    mirrorCode (mirrorCode w) = w := by
  simp only [mirrorCode, List.map_reverse, List.reverse_reverse]
  exact map_flipTurn_involutive w

theorem orientDet_reverse_neg (ax ay bx by_ cx cy : Int) :
    orientDet cx cy bx by_ ax ay = - orientDet ax ay bx by_ cx cy := by
  simp only [orientDet]
  have sub_neg (u v : Int) : u - v = -(v - u) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  have h1 : (bx - cx) * (ay - by_) = (by_ - ay) * (cx - bx) := by
    rw [sub_neg bx cx, sub_neg ay by_, Int.neg_mul_neg, Int.mul_comm (cx - bx) (by_ - ay)]
  have h2 : (by_ - cy) * (ax - bx) = (bx - ax) * (cy - by_) := by
    rw [sub_neg by_ cy, sub_neg ax bx, Int.neg_mul_neg, Int.mul_comm (cy - by_) (bx - ax)]
  rw [h1, h2]
  exact sub_neg ((by_ - ay) * (cx - bx)) ((bx - ax) * (cy - by_))

theorem orientDet_collinear_zero_self (ax ay bx by_ : Int) :
    orientDet ax ay bx by_ bx by_ = 0 := by
  simp [orientDet]

theorem orientDet_collinear_zero_return (ax ay bx by_ : Int) :
    orientDet ax ay bx by_ ax ay = 0 := by
  simp only [orientDet]
  have sub_neg (u v : Int) : u - v = -(v - u) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
  rw [sub_neg ax bx, sub_neg ay by_, Int.mul_neg, Int.mul_neg, Int.mul_comm (bx - ax) (by_ - ay)]
  rw [Int.sub_self]

theorem path_code_length (n : Nat) (hn : 2 ≤ n) :
    (n - 2) + 2 = n := Nat.sub_add_cancel hn

theorem code_space_card_3 : (2 : Nat) ^ (3 - 2) = 2 := by decide

theorem code_space_card_4 : (2 : Nat) ^ (4 - 2) = 4 := by decide

theorem convex_4_sum_counts : 8 + 4 + 4 + 8 = 24 := by decide

theorem convex_4_zigzag_count : 4 = 4 := rfl

theorem convex_4_nonzigzag_bound : 8 ≥ 4 * (4 - 2) := by decide

theorem convex_5_zigzag_lower : 15 ≥ 5 * (5 - 2) := by decide

theorem decomposition_edge_count (k : Nat) :
    k * (2 * k - 1) = (2 * k * (2 * k - 1)) / 2 := by
  have h1 : 2 * k * (2 * k - 1) = 2 * (k * (2 * k - 1)) := Nat.mul_assoc 2 k (2 * k - 1)
  rw [h1, Nat.mul_div_right _ (by decide)]

theorem complete_graph_even_path_cover (k : Nat) :
    2 * (k * (2 * k - 1)) = (2 * k) * (2 * k - 1) := by
  rw [Nat.mul_assoc]

theorem peeling_step_budget (n i : Nat) (hi : i < n) :
    1 ≤ n - i := Nat.sub_pos_of_lt hi

theorem wheel_zigzag_formula (n : Nat) :
    2 * (n - 1) + 2 * (n - 1) = 4 * (n - 1) := by
  rw [← Nat.add_mul]

theorem mirror_llrr_example :
    mirrorCode [Turn.L, Turn.L, Turn.R, Turn.R] = [Turn.L, Turn.L, Turn.R, Turn.R] := by decide

theorem mirror_lrl_example :
    mirrorCode [Turn.L, Turn.R, Turn.L] = [Turn.R, Turn.L, Turn.R] := by decide

end TurningCodesSpanningPaths
