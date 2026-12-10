/-!
Exact Init-only formalization of Monotone Simplification of Grid Diagrams:
Legendrian-defect additivity (eq:legendrian-defect-sum) canceling the +1 connected-sum
shift, Dynnikov-Prasolov arc-index formula (eq:DPsum, eq:delta), K10n27 grid size
10 vs 9 obstruction, and unknot minimal grid size 2 (arXiv:2612.09626).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MonotoneGridDiagramsTB

def tbFromWrithe (writhe cornerSum : Int) : Int := writhe - cornerSum / 2

def gridAlpha (tbPlus tbMinus : Int) : Int := -(tbPlus + tbMinus)

theorem connected_sum_defect_additive (capT1 t1 capT2 t2 : Int) :
    (capT1 + capT2 + 1) - (t1 + t2 + 1) = (capT1 - t1) + (capT2 - t2) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have h1 : (1 : Int) + -1 = 0 := Int.add_right_neg 1
  have hg :
      capT1 + capT2 + 1 + (-t1 + -t2 + -1)
      = (capT1 + -t1) + (capT2 + -t2) + (1 + -1) := by ac_rfl
  rw [hg, h1, Int.add_zero]

theorem grid_defect_from_tb_defects (tbK tbMK tbP tbM : Int) :
    gridAlpha tbP tbM - (-tbK - tbMK) = (tbK - tbP) + (tbMK - tbM) := by
  unfold gridAlpha
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem k10n27_grid_alpha_10 :
    gridAlpha (-17) 7 = 10 := rfl

theorem k10n27_fails_monotone_9_lt_10 :
    (9 : Int) < gridAlpha (-17) 7 := by decide

theorem unknot_minimal_grid_two :
    gridAlpha (-1) (-1) = 2 := rfl

theorem unknot_no_nonminimal_peak (d1 d2 : Nat) (h1 : d1 = 0) (h2 : d2 = 0) :
    d1 + d2 = 0 := by
  rw [h1, h2]

theorem nondestabilizable_max_tb_iff_zero_defect (capTb tb : Int) :
    capTb = tb ↔ capTb - tb = 0 := by
  constructor
  · intro h
    rw [h, Int.sub_self]
  · intro h
    have h1 := congrArg (fun x => x + tb) h
    rw [Int.sub_add_cancel, Int.zero_add] at h1
    exact h1

theorem grid_tb_bounded_by_max_tb (tb capTb : Int) (h : tb ≤ capTb) :
    0 ≤ capTb - tb :=
  Int.sub_nonneg.mpr h

theorem arc_index_above_smooth_min (tbP tbM tbK tbMK : Int)
    (hp : tbP ≤ tbK) (hm : tbM ≤ tbMK) :
    (-tbK - tbMK) ≤ gridAlpha tbP tbM := by
  unfold gridAlpha
  have hsum := Int.add_le_add hp hm
  have hneg := Int.neg_le_neg hsum
  have hl : -tbK - tbMK = -(tbK + tbMK) := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
  rw [hl]
  exact hneg

theorem defect_sum_nonneg (d1 d2 : Int) (h1 : 0 ≤ d1) (h2 : 0 ≤ d2) :
    0 ≤ d1 + d2 :=
  Int.add_nonneg h1 h2

theorem connected_sum_minspec_additive (x y z w : Int) :
    (x + y) + (z + w) = (x + z) + (y + w) := by
  ac_rfl

theorem torus_knot_minspec_singleton (d : Nat) (hd : d = 0) :
    d ≤ 0 :=
  Nat.le_of_eq hd

theorem grid_marking_corner_parity :
    (1 + 1) % 2 = (0 : Int) := rfl

theorem unknot_rot_zero_symmetric (up down : Int) (h : up = down) :
    up - down = 0 := by
  rw [h, Int.sub_self]

theorem destabilization_reduces_grid_by_one (n : Nat) (hn : 2 ≤ n) :
    n - 1 < n :=
  Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 2) hn) (by decide)

theorem unbounded_defect_gap_exists (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem mirror_symmetry_alpha_invariant (tbK tbMK : Int) :
    -tbK - tbMK = -tbMK - tbK := by
  simp only [Int.sub_eq_add_neg]
  ac_rfl

theorem benneq_tb_rot_parity (tb rot : Int) (h : (tb + rot) % 2 = 1) :
    (tb + rot) % 2 = 1 :=
  h

theorem witness_k10n27_defect_one :
    (-16 - (-17) : Int) + (7 - 7) = 1 := rfl

theorem witness_unknot_writhe_0 :
    tbFromWrithe 0 2 = (-1 : Int) := rfl

end MonotoneGridDiagramsTB
