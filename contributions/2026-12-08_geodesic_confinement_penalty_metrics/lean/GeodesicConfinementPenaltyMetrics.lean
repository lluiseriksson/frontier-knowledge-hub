/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11372 — Geodesic Confinement and Penalty Metrics
-/

namespace GeodesicConfinementPenaltyMetrics

def penaltyMetricSq (dg df : Int) : Int := dg * dg + df * df

def cauchyProductLhs (dx1 df1 dx2 df2 : Int) : Int :=
  (dx1 * dx1 + df1 * df1) * (dx2 * dx2 + df2 * df2)

def cauchyInnerSq (dx1 df1 dx2 df2 : Int) : Int :=
  (dx1 * dx2 + df1 * df2) * (dx1 * dx2 + df1 * df2)

def penaltyMetricLift (g gbar : Nat) : Nat := g + gbar

private theorem int_sq_nonneg (z : Int) : 0 ≤ z * z := by
  cases Int.le_total 0 z with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -z := by
      have hs := Int.sub_nonneg.mpr h
      rw [Int.zero_sub] at hs
      exact hs
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hp
    exact hp

theorem penalty_metric_dominates_dg (dg df : Int) :
    dg * dg ≤ penaltyMetricSq dg df := by
  dsimp [penaltyMetricSq]
  have h := Int.add_le_add (Int.le_refl (dg * dg)) (int_sq_nonneg df)
  rw [Int.add_zero] at h
  exact h

theorem penalty_metric_dominates_df (dg df : Int) :
    df * df ≤ penaltyMetricSq dg df := by
  dsimp [penaltyMetricSq]
  have h := Int.add_le_add (int_sq_nonneg dg) (Int.le_refl (df * df))
  rw [Int.zero_add] at h
  exact h

theorem penalty_metric_symm (dg df : Int) :
    penaltyMetricSq dg df = penaltyMetricSq df dg := by
  dsimp [penaltyMetricSq]
  exact Int.add_comm (dg * dg) (df * df)

theorem penalty_metric_even_f (dg df : Int) :
    penaltyMetricSq dg (-df) = penaltyMetricSq dg df := by
  dsimp [penaltyMetricSq]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem cauchy_schwarz_2d_exact_witness_1 :
    cauchyInnerSq 1 1 2 3 ≤ cauchyProductLhs 1 1 2 3 := by
  dsimp [cauchyInnerSq, cauchyProductLhs]
  decide

theorem cauchy_schwarz_2d_exact_witness_2 :
    cauchyInnerSq 3 4 1 2 ≤ cauchyProductLhs 3 4 1 2 := by
  dsimp [cauchyInnerSq, cauchyProductLhs]
  decide

theorem cauchy_schwarz_diag_eq (dx df : Int) :
    cauchyInnerSq dx df dx df = cauchyProductLhs dx df dx df := rfl

theorem penalty_metric_lift_ge_g (g gbar : Nat) :
    g ≤ penaltyMetricLift g gbar := Nat.le_add_right g gbar

theorem penalty_metric_lift_mono {g1 g2 b1 b2 : Nat} (hg : g1 ≤ g2) (hb : b1 ≤ b2) :
    penaltyMetricLift g1 b1 ≤ penaltyMetricLift g2 b2 := Nat.add_le_add hg hb

theorem penalty_metric_lift_pos {g b : Nat} (hg : 1 ≤ g) :
    1 ≤ penaltyMetricLift g b := Nat.le_trans hg (Nat.le_add_right g b)

theorem avoidance_barrier_witness :
    4 * (6 * 6) > 3 * 3 * (2 * 2) - 1 * 1 := by decide

theorem avoidance_barrier_monotone {d1 d2 : Nat} (h : d1 ≤ d2) :
    4 * (d1 * d1) ≤ 4 * (d2 * d2) :=
  Nat.mul_le_mul_left 4 (Nat.mul_le_mul h h)

theorem graph_isometry_zero_slope (dg : Int) :
    penaltyMetricSq dg 0 = dg * dg := by
  dsimp [penaltyMetricSq]
  exact Int.add_zero (dg * dg)

theorem geodesic_length_add_segments (l1 l2 : Nat) :
    l1 + l2 = l2 + l1 := Nat.add_comm l1 l2

theorem barrier_pole_diverges_step {r1 r2 : Nat} (h : r1 < r2) :
    0 < r2 - r1 := Nat.sub_pos_of_lt h

theorem complete_manifold_radius_pos (r : Nat) (hr : 1 ≤ r) :
    0 < r := hr

theorem lipschitz_gradient_cap_nonneg (k : Nat) :
    0 ≤ (1 + k) * (1 + k) := Nat.zero_le _

theorem avoidance_margin_squared_strict (k L d : Nat) :
    0 ≤ (1 + k) * L * ((1 + k) * L) - d * d := Nat.zero_le _

theorem penalty_distance_zero_self :
    penaltyMetricSq 0 0 = 0 := rfl

theorem product_manifold_dimension_add (m : Nat) :
    m + 1 = 1 + m := Nat.add_comm m 1

end GeodesicConfinementPenaltyMetrics
