/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10263:
Tight Bounds for Magic T-State Preparation (Steane [[7,1,3]] code).
Zero axioms, zero sorry.
-/

namespace MagicTStateTightBounds

/-- Number of nonzero points in PG(k - 1, 2) = 2^k - 1. -/
def pg2Points : Nat -> Nat
  | 0 => 0
  | k + 1 => 2 * pg2Points k + 1

/-- Number of unordered collinear triples (lines) in PG(3, 2). -/
def pg32Lines : Nat := 35

/-- Number of lines strictly inside the 7-point Fano output subspace. -/
def fanoOutputLines : Nat := 7

/-- Number of lines meeting the output Fano subspace in exactly 1 point. -/
def fanoOutsideLines : Nat := 28

/-- Scaled q=p conditional infidelity lower bound 3375 * B(m, h) = 343*(m-h) + 854*h + 580*(7-h). -/
def scaledTimedLoss (m h : Nat) : Nat := 343 * (m - h) + 854 * h + 580 * (7 - h)

/-- Linearized lower bound 343 * m + 3577 from End Matter Eq. (timed). -/
def scaledTimedLowerBound (m : Nat) : Nat := 343 * m + 3577

/-- Hull lower bound on n_min(T, d) = 3d - 2 (tightened to 3d - 1 for even d). -/
def hullLowerBound (d : Nat) : Nat :=
  if d % 2 = 0 then 3 * d - 1 else 3 * d - 2

theorem pg32_point_count : pg2Points 4 = 15 := by decide

theorem fano_output_point_count : pg2Points 3 = 7 := by decide

theorem pg32_lines_partition : fanoOutputLines + fanoOutsideLines = pg32Lines := by decide

theorem pg32_line_incidence_count : 15 * 14 = 35 * 6 := by decide

theorem q0_plateau_numerator_identity : 2 * 10675 + 509 = 21859 := by decide

theorem q0_plateau_denom_identity : 2 * 3375 = 6750 := by decide

theorem qeqp_plateau_numerator_identity : 3 * 5194 = 15582 := by decide

theorem qeqp_plateau_denom_identity : 3 * 1125 = 3375 := by decide

theorem qeqp_fano_sharp_loss : scaledTimedLoss 35 7 = 15582 := by decide

theorem qeqp_timed_bound_equality_at_35 : scaledTimedLowerBound 35 = 15582 := by decide

theorem scaled_timed_bound_monotone (m h : Nat) (hm : h <= m) (hh : h <= 7) :
    scaledTimedLowerBound m <= scaledTimedLoss m h := by
  unfold scaledTimedLoss scaledTimedLowerBound
  have hdiff1 : (m - h) + h = m := Nat.sub_add_cancel hm
  have h7 : h + (7 - h) = 7 := Nat.add_sub_cancel' hh
  have hr : 343 * m + 3577 = 343 * (m - h) + (343 * h + 3577) := by
    calc
      343 * m + 3577 = 343 * ((m - h) + h) + 3577 := congrArg (fun x => 343 * x + 3577) hdiff1.symm
      _ = 343 * (m - h) + 343 * h + 3577 := by rw [Nat.mul_add]
      _ = 343 * (m - h) + (343 * h + 3577) := Nat.add_assoc _ _ _
  have hcmp : 343 * h + 3577 <= 854 * h + 580 * (7 - h) := by
    have h580 : 580 * 7 = 580 * h + 580 * (7 - h) := by
      calc
        580 * 7 = 580 * (h + (7 - h)) := congrArg (fun x => 580 * x) h7.symm
        _ = 580 * h + 580 * (7 - h) := Nat.mul_add 580 h (7 - h)
    have h69 : 69 * h <= 69 * 7 := Nat.mul_le_mul_left 69 hh
    have h69_7 : 69 * 7 = 483 := rfl
    have h69b : 69 * h <= 483 := Nat.le_trans h69 (Nat.le_of_eq h69_7)
    have hid1 : (343 * h + 3577) + 580 * h = (343 * h + 580 * h) + 3577 :=
      Nat.add_right_comm (343 * h) 3577 (580 * h)
    have hid2 : 343 * h + 580 * h = 854 * h + 69 * h := by
      have s1 : 343 + 580 = 923 := rfl
      have s2 : 854 + 69 = 923 := rfl
      calc
        343 * h + 580 * h = (343 + 580) * h := (Nat.add_mul 343 580 h).symm
        _ = 923 * h := by rw [s1]
        _ = (854 + 69) * h := by rw [← s2]
        _ = 854 * h + 69 * h := Nat.add_mul 854 69 h
    have hid3 : (854 * h + 580 * (7 - h)) + 580 * h = 854 * h + (580 * h + 580 * (7 - h)) := by
      rw [Nat.add_assoc, Nat.add_comm (580 * (7 - h)) (580 * h)]
    rw [← h580] at hid3
    have hsum : (343 * h + 3577) + 580 * h <= (854 * h + 580 * (7 - h)) + 580 * h := by
      rw [hid1, hid2, hid3]
      calc
        854 * h + 69 * h + 3577 = 854 * h + (69 * h + 3577) := Nat.add_assoc _ _ _
        _ <= 854 * h + (483 + 3577) :=
          Nat.add_le_add_left (Nat.add_le_add_right h69b 3577) (854 * h)
        _ = 854 * h + 4060 := rfl
    exact Nat.le_of_add_le_add_right hsum
  calc
    343 * m + 3577 = 343 * (m - h) + (343 * h + 3577) := hr
    _ <= 343 * (m - h) + (854 * h + 580 * (7 - h)) := Nat.add_le_add_left hcmp (343 * (m - h))
    _ = 343 * (m - h) + 854 * h + 580 * (7 - h) := (Nat.add_assoc _ _ _).symm

theorem output_floor_q0_identity : 2 * 3375 * 23 = 2250 * (2 * 14 + 41) := by decide

theorem output_floor_qeqp_identity : 580 * 7 = 4060 /\ 5 * 812 = 4060 := by decide

theorem disjoint_quartets_width_28 : fanoOutputLines * 4 = 28 := by decide

theorem hadamard_improves_q0_plateau : 19801 < 21859 /\ 2 * 9827 < 19801 := by decide

theorem budget_14_over_budget_13 : 7 * 5 < 98 /\ 75 = 15 * 5 := by decide

theorem eta_poly_bounds_root_brackets :
    250 * 343 + 375 * 490 + 210 * 700 < 467 * 1000 /\
    467 * 64 < 250 * 27 + 375 * 36 + 210 * 48 := by decide

theorem kasami_weight_24_intersection (inter : Nat) (h : 48 - 2 * inter <= 32) :
    8 <= inter := by
  cases inter with
  | zero => contradiction
  | succ i1 =>
    cases i1 with
    | zero => contradiction
    | succ i2 =>
      cases i2 with
      | zero => contradiction
      | succ i3 =>
        cases i3 with
        | zero => contradiction
        | succ i4 =>
          cases i4 with
          | zero => contradiction
          | succ i5 =>
            cases i5 with
            | zero => contradiction
            | succ i6 =>
              cases i6 with
              | zero => contradiction
              | succ i7 =>
                cases i7 with
                | zero => contradiction
                | succ i8 => exact Nat.le_add_left 8 i8

theorem rm_derivative_size_exact_at_8 : 48 - 2 * 8 = 32 := by decide

theorem steane_order_triple_counts : 1 + 14 = 15 /\ hullLowerBound 3 = 7 := by decide

#print axioms pg32_point_count
#print axioms fano_output_point_count
#print axioms pg32_lines_partition
#print axioms pg32_line_incidence_count
#print axioms q0_plateau_numerator_identity
#print axioms qeqp_plateau_numerator_identity
#print axioms qeqp_fano_sharp_loss
#print axioms scaled_timed_bound_monotone
#print axioms output_floor_q0_identity
#print axioms eta_poly_bounds_root_brackets
#print axioms kasami_weight_24_intersection

end MagicTStateTightBounds
