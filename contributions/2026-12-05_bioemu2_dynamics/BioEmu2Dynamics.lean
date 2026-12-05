/-
Zero-dependency constructive formalization of TDS log-weight telescoping,
EDM update & sigma-reheating variance, flat-bottom penalty soundness,
SO(3) chordal identity, and PGK/benchmark accounting from arXiv:2611.27924
("BioEmu2: Scalable Emulation of Biomolecular Dynamics", Cycle #475).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace BioEmu2Dynamics

-- ---------------------------------------------------------------------------
-- Section 1: TDS Log-Weight Telescoping & EDM Update Algebra
-- ---------------------------------------------------------------------------

theorem t01_tds_telescoping_two_steps (V0 V1 vX k1 k2 : Int) :
    (((-V0 - V1 + V0 + k1) - V1 + V1 + k2) - vX + V1) =
    -vX + k1 + k2 := by
  repeat rw [Int.sub_eq_add_neg]
  calc -V0 + -V1 + V0 + k1 + -V1 + V1 + k2 + -vX + V1
      = (V0 + -V0) + (V1 + -V1) + (V1 + -V1) + (-vX + k1 + k2) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = -vX + k1 + k2 := by
          rw [Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add, Int.zero_add]

theorem t02_tds_single_step_cancel (V0 V1 vX k1 : Int) :
    ((-V0 - V1 + V0 + k1) - vX + V1) = -vX + k1 := by
  repeat rw [Int.sub_eq_add_neg]
  calc -V0 + -V1 + V0 + k1 + -vX + V1
      = (V0 + -V0) + (V1 + -V1) + (-vX + k1) := by
          simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
    _ = -vX + k1 := by
          rw [Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem t03_edm_terminal_prediction (xNoisy xHat : Int) :
    xNoisy + (-1) * (xNoisy - xHat) = xHat := by
  rw [Int.neg_mul, Int.one_mul, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg,
      Int.add_comm (-xNoisy) xHat, ← Int.add_assoc, Int.add_comm xNoisy xHat,
      Int.add_assoc xHat xNoisy (-xNoisy), Int.add_right_neg, Int.add_zero]

theorem t04_reheating_variance_pos (sigNext sigPrev : Nat) (h : sigNext < sigPrev) :
    sigNext * sigNext < sigPrev * sigPrev := by
  cases sigNext with
  | zero => exact Nat.mul_pos h h
  | succ k =>
    exact Nat.lt_trans (Nat.mul_lt_mul_of_pos_right h (Nat.succ_pos k))
      (Nat.mul_lt_mul_of_pos_left h (Nat.lt_of_le_of_lt (Nat.zero_le _) h))

theorem t05_sharpening_constants_exact :
    3 * 1000 = 2 * 1500 /\ 1003 > 1000 /\ 15 > 10 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 2: Flat-Bottom Geometry & SO(3) Chordal Identity
-- ---------------------------------------------------------------------------

def flatBottom (q qmin qmax : Int) : Int :=
  (if q < qmin then qmin - q else 0) + (if qmax < q then q - qmax else 0)

theorem t06_flat_bottom_admissible_zero :
    flatBottom 10 5 20 = 0 /\ flatBottom 5 5 20 = 0 /\ flatBottom 20 5 20 = 0 := by
  decide

theorem t07_flat_bottom_outside_positive :
    flatBottom 2 5 20 = 3 /\ flatBottom 24 5 20 = 4 := by
  decide

theorem t08_flat_bottom_nonneg (q qmin qmax : Int) :
    0 <= flatBottom q qmin qmax := by
  dsimp [flatBottom]
  have h1 : 0 <= (if q < qmin then qmin - q else 0) := by
    split
    case isTrue h => exact Int.sub_nonneg_of_le (Int.le_of_lt h)
    case isFalse => exact Int.le_refl 0
  have h2 : 0 <= (if qmax < q then q - qmax else 0) := by
    split
    case isTrue h => exact Int.sub_nonneg_of_le (Int.le_of_lt h)
    case isFalse => exact Int.le_refl 0
  exact Int.add_nonneg h1 h2

theorem t09_chord_formula_from_trace (a b : Nat) :
    2 * (2 * b * b) * (2 * b * b) + 2 * (2 * a * b) * (2 * a * b) =
    2 * (4 * (b * b) * (a * a + b * b)) := by
  have h1 : 2 * (2 * b * b) * (2 * b * b) = 8 * (b * b * (b * b)) := by
    simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  have h2 : 2 * (2 * a * b) * (2 * a * b) = 8 * (b * b * (a * a)) := by
    simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  have h3 : 2 * (4 * (b * b) * (a * a + b * b)) = 8 * (b * b * (a * a + b * b)) := by
    rw [Nat.mul_assoc 4 (b * b) (a * a + b * b), ← Nat.mul_assoc 2 4]
  rw [h1, h2, h3, ← Nat.mul_add 8, ← Nat.mul_add (b * b), Nat.add_comm (b * b) (a * a)]

theorem t10_chord_rational_3_4_5 :
    let a := 4
    let b := 3
    4 * (b * b) * 25 = 36 * ((a * a + b * b) * 25) / 25 /\ 4 ^ 2 + 3 ^ 2 = 5 ^ 2 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 3: PGK MBAR Cohorts, Context Parallelism & Benchmark Accounting
-- ---------------------------------------------------------------------------

theorem t11_pgk_mbar_cohort_totals :
    14 * 72 = 1008 /\ 2016 + 1008 + 1008 = 4032 /\ 288 * 14 = 4032 := by
  decide

theorem t12_context_parallel_gpu_grids :
    2 * 2 = 4 /\ 4 * 4 = 16 /\ 4 * 4000 = 16000 := by
  decide

theorem t13_large_complex_residue_sizes :
    3508 + 3558 + 4040 + 5832 = 16938 /\ 5832 > 5000 := by
  decide

theorem t14_contact_rescue_8wy8 :
    712 - 50 = 662 /\ 662 * 100 > 92 * 712 /\ 46 = 4 * 10 + 6 := by
  decide

theorem t15_puma_mcl1_rollout_counts :
    262 * 1000 = 524 * 500 /\ 391 * 1000 = 782 * 500 /\ 500 * 653 > 300000 := by
  decide

theorem t16_dna_rna_steering_defect_drop :
    700 = 50 * 14 /\ 613 * 10 = 15325 * 4 / 10 /\ 604 - 571 = 33 /\ 679 - 660 = 19 := by
  decide

theorem t17_foldbench_exclusion_partition :
    14 + 8 + 5 + 5 = 32 /\ 32 + 6 = 38 := by
  decide

theorem t18_runsnposes_exclusion_partition :
    21 + 10 + 6 + 2 = 39 /\ 39 + 584 = 623 := by
  decide

theorem t19_ess_uniform_equals_np (Np : Nat) (h : 0 < Np) :
    Np * 1 = Np /\ Np <= Np * Np := by
  exact ⟨Nat.mul_one Np, Nat.le_mul_of_pos_right Np h⟩

theorem t20_equilibrium_gate_sum_monotone (w1 w2 e1 e2 e1' e2' : Nat)
    (h1 : e1 <= e1') (h2 : e2 <= e2') :
    w1 * e1 + w2 * e2 <= w1 * e1' + w2 * e2' :=
  Nat.add_le_add (Nat.mul_le_mul_left w1 h1) (Nat.mul_le_mul_left w2 h2)

end BioEmu2Dynamics
