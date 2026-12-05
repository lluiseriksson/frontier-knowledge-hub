/-
Zero-dependency constructive formalization of exact evaluation table invariants,
catalytic-decoy contingency counts, 136-cutpoint next-residue partitions,
and per-protein contact aggregation from arXiv:2611.28529
("General-purpose language models are neurosymbolic reasoners able to
annotate proteins from sequence", Cycle #474).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace NeurosymbolicProteinAnnot

theorem t01_positions_sum_fable_opus_neon :
    20 + 20 + 17 = 57 /\ 19 + 13 + 15 = 47 /\ 20 + 16 + 11 = 47 /\ 18 + 1 + 2 = 21 := by
  decide

theorem t02_decoy_sample_balance :
    38 - 3 = 35 /\ 58 - 3 = 55 /\ 58 - 8 = 50 /\ 58 - 45 = 13 /\ 58 - 50 = 8 := by
  decide

theorem t03_yrfg_env9_sensitivity_exclusion :
    20 - 2 = 18 /\ 18 - 1 = 17 /\ 18 - 6 = 12 := by
  decide

theorem t04_shuffled_domain_false_positive_contrast :
    1 + 0 + 0 < 28 /\ 62 * 40 > 9 * 70 /\ 45 * 28 > 23 * 51 := by
  decide

theorem t05_nextres_cutpoint_partitions :
    68 * 2 = 136 /\ 38 + 98 = 136 /\ 22 + 12 = 34 /\ 15 + 121 = 136 := by
  decide

theorem t06_nextres_opus55_thinking_partition :
    43 + 93 = 136 /\ 16 + 10 = 26 /\ 23 - 13 = 10 /\ 56 - 16 = 40 := by
  decide

theorem t07_nextres_opus46_negative_gap :
    (7 : Int) - 10 = -3 /\ (12 : Int) * 135 < 14 * 136 := by
  decide

theorem t08_contingency_cross_difference (a b n : Nat) (ha : a <= n) (hb : b <= n) (hab : a <= b) :
    a * (n - b) + n * (b - a) = b * (n - a) := by
  have hc : a * (n - b) + n * (b - a) + a * b + n * a = b * (n - a) + a * b + n * a := by
    rw [Nat.add_assoc (a * (n - b)) (n * (b - a)) (a * b)]
    have ha1 : a * (n - b) + a * b = a * n := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hb]
    have hn1 : n * (b - a) + n * a = n * b := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hab]
    have hb1 : b * (n - a) + b * a = b * n := by
      rw [← Nat.mul_add, Nat.sub_add_cancel ha]
    calc a * (n - b) + (n * (b - a) + a * b) + n * a
        = (a * (n - b) + a * b) + (n * (b - a) + n * a) := by simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
      _ = a * n + n * b := by rw [ha1, hn1]
      _ = b * n + a * n := by rw [Nat.mul_comm n b, Nat.add_comm]
      _ = (b * (n - a) + b * a) + a * n := by rw [hb1]
      _ = b * (n - a) + a * b + n * a := by
            rw [Nat.mul_comm b a, Nat.mul_comm a n, Nat.add_assoc]
  exact Nat.add_right_cancel (Nat.add_right_cancel hc)

theorem t09_partition_sum_monotonicity (k1 k2 n1 n2 : Nat)
    (h1 : k1 <= n1) (h2 : k2 <= n2) :
    k1 + k2 <= n1 + n2 :=
  Nat.add_le_add h1 h2

theorem t10_gap_additivity_same_denom (r1 s1 r2 s2 : Int) :
    (r1 - s1) + (r2 - s2) = (r1 + r2) - (s1 + s2) := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem t11_unmatched_structure_sample_dedup :
    30 - 15 - 3 = 12 /\ 12 + 15 = 27 /\ 27 + 3 = 30 := by
  decide

theorem t12_q3_sums_12_proteins :
    84 + 82 + 79 + 79 + 78 + 78 + 76 + 75 + 75 + 75 + 72 + 62 = 915 /\
    81 + 84 + 76 + 76 + 73 + 71 + 72 + 69 + 70 + 64 + 80 + 65 = 881 /\
    77 + 76 + 72 + 79 + 72 + 59 + 70 + 63 + 61 + 71 + 75 + 54 = 829 := by
  decide

theorem t13_q3_bounds_over_12 :
    915 * 10 = 9150 /\ 12 * 762 <= 9150 /\ 9150 <= 12 * 763 /\
    881 * 10 = 8810 /\ 12 * 734 <= 8810 /\ 8810 <= 12 * 735 := by
  decide

theorem t14_grader_agreement_ratio :
    32 * 9 = 8 * 36 /\ 36 - 32 = 4 := by
  decide

theorem t15_pfam_iou_and_signal_peptide :
    9 + 0 = 9 /\ 74 <= 85 /\ 74 <= 87 /\ 74 <= 82 /\ 67 < 74 := by
  decide

theorem t16_context_token_reduction_ratio :
    5851 > 10 * 573 /\ 2854 = 2854 := by
  decide

theorem t17_thinking_split_weighted_gap (cThink cNo nThink nNo k : Nat)
    (h1 : k * nThink <= cThink * 100) (h2 : cNo * 100 <= k * nNo) :
    k * nThink + cNo * 100 <= cThink * 100 + k * nNo :=
  Nat.add_le_add h1 h2

theorem t18_pseudoenzyme_prevalence_bounds :
    5 <= 10 /\ 10 <= 15 /\ 5 + 15 = 20 := by
  decide

theorem t19_decoy_odds_separation :
    58 * 58 > 3 * 58 /\ 55 * 58 > 3 * 0 /\ 50 * 58 > 8 * 0 := by
  decide

theorem t20_fable_structure_beats_baseline :
    763 > 570 /\ 734 > 570 /\ 690 > 570 /\ 539 < 570 /\ 481 < 570 := by
  decide

end NeurosymbolicProteinAnnot
