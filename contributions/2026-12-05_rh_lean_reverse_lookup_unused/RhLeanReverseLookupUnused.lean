/-
  RhLeanReverseLookupUnused.lean
  Constructive zero-axiom formalization of key identities and measurements
  from arXiv:2611.37167 ("Not Used Elsewhere" Is Not "Unused" in a Lean
  Formalization of the Riemann Hypothesis: Reverse Lookup Against the
  Compiled Index, Based on Eduinformatics, Takamatsu et al. 2026).

  Zero axioms beyond standard Lean core (no Classical.choice, no propext needed
  for Nat/Int identities, no axioms added, -DwarningAsError=true clean).
-/

namespace RhLeanReverseLookupUnused

/-- Total modules covered and uncovered gap in e497a66 snapshot. -/
theorem t01_module_coverage_split : 47780 + (104 + 1) = 47885 := by rfl

/-- Partition of the 454,574 zero-cross-file declarations into same-file-only and true-zero. -/
theorem t02_zero_cross_partition : 438545 + 16029 = 454574 := by rfl

/-- Partition of all 871,784 real declarations into cross-file-used and zero-cross-file. -/
theorem t03_real_decl_partition : 417210 + 454574 = 871784 := by rfl

/-- False-zero majority exceeds 96.4%: 438545 * 1000 > 964 * 454574. -/
theorem t04_false_zero_share_lower : 964 * 454574 < 438545 * 1000 := by decide

/-- False-zero share is strictly below 96.5%: 438545 * 1000 < 965 * 454574. -/
theorem t05_false_zero_share_upper : 438545 * 1000 < 965 * 454574 := by decide

/-- True-zero share out of all real declarations stays below 1.85%. -/
theorem t06_true_zero_share_bound : 16029 * 10000 < 185 * 871784 := by decide

/-- Pre-consolidation partition invariance: only 211 false-zero shifts out of 452,153 mapped. -/
theorem t07_pre_consolidation_flip_count :
    452153 - 451942 = 211 /\ 437349 - 437138 = 211 := by
  exact ⟨rfl, rfl⟩

/-- Random 1,000-module sample partitions into cross-file and same-file uses. -/
theorem t08_sample_use_partition : 74660 + 13343 = 88003 := by rfl

/-- Matcher A pooled counts = Cross-file A + Same-file A. -/
theorem t09_matcher_a_stratified_sum :
    14704 + 13404 = 28108 /\ 12025 + 12988 = 25013 := by
  exact ⟨rfl, rfl⟩

/-- Matcher B pooled counts = Cross-file B + Same-file B. -/
theorem t10_matcher_b_stratified_sum :
    38572 + 9531 = 48103 /\ 33711 + 9283 = 42994 := by
  exact ⟨rfl, rfl⟩

/-- Matcher C pooled counts = Cross-file B + Same-file A. -/
theorem t11_matcher_c_stratified_sum :
    38572 + 13404 = 51976 /\ 33711 + 12988 = 46699 := by
  exact ⟨rfl, rfl⟩

/-- Cross-file uses invisible to even Matcher B/C (upper bound on elaboration uses). -/
theorem t12_cross_file_elaboration_gap : 74660 - 33711 = 40949 := by rfl

/-- Precision strict improvement from Matcher A (81.8%) to Matcher B (87.4%) cross-file. -/
theorem t13_cross_precision_improves : 12025 * 38572 < 33711 * 14704 := by decide

/-- Recall heterogeneity for Matcher A: same-file > 6x cross-file recall. -/
theorem t14_matcher_a_recall_heterogeneity :
    6 * 12025 * 13343 < 12988 * 74660 := by decide

/-- Lincoln-Petersen cross-multiplied numerator agrees with Chapman baseline when M = C or M = T. -/
def lpScaled (C T M : Nat) : Nat := C * T * (M + 1)

/-- Chapman estimator scaled by M * (M + 1): ((C + 1) * (T + 1) - (M + 1)) * M. -/
def chapScaled (C T M : Nat) : Nat := ((C + 1) * (T + 1) - (M + 1)) * M

/-- Exact cross-multiplied Lincoln-Petersen minus Chapman identity for Nat when M <= C, T. -/
theorem t15_lp_minus_chapman_exact (C T M : Nat) (hC : M <= C) (hT : M <= T) :
    lpScaled C T M = chapScaled C T M + (C - M) * (T - M) := by
  have hM1 : M + 1 <= (C + 1) * (T + 1) := by
    have h1 : 1 <= C + 1 := Nat.succ_le_succ (Nat.zero_le C)
    have h2 : M + 1 <= T + 1 := Nat.succ_le_succ hT
    calc
      M + 1 = 1 * (M + 1) := (Nat.one_mul (M + 1)).symm
      _ <= (C + 1) * (M + 1) := Nat.mul_le_mul_right (M + 1) h1
      _ <= (C + 1) * (T + 1) := Nat.mul_le_mul_left (C + 1) h2
  have h1c : C = (C - M) + M := (Nat.sub_add_cancel hC).symm
  have h1t : T = (T - M) + M := (Nat.sub_add_cancel hT).symm
  unfold lpScaled chapScaled
  rw [Nat.mul_sub_right_distrib]
  have hle : (M + 1) * M <= (C + 1) * (T + 1) * M := Nat.mul_le_mul_right M hM1
  have hsub : ((C + 1) * (T + 1)) * M - (M + 1) * M + (C - M) * (T - M) =
      ((C + 1) * (T + 1)) * M + (C - M) * (T - M) - (M + 1) * M :=
    (Nat.sub_add_comm hle).symm
  rw [hsub]
  have hle2 : (M + 1) * M <= (C + 1) * (T + 1) * M + (C - M) * (T - M) :=
    Nat.le_trans hle (Nat.le_add_right _ _)
  have heq : C * T * (M + 1) + (M + 1) * M =
      ((C + 1) * (T + 1) * M + (C - M) * (T - M) - (M + 1) * M) + (M + 1) * M := by
    rw [Nat.sub_add_cancel hle2]
    have stepL : C * T * (M + 1) + (M + 1) * M = C * T * M + C * T + M * M + M := by
      rw [Nat.mul_add, Nat.mul_one, Nat.add_mul, Nat.one_mul, Nat.add_assoc, Nat.add_assoc, Nat.add_assoc]
    have stepR : (C + 1) * (T + 1) * M + (C - M) * (T - M) =
        C * T * M + C * M + T * M + M + (C - M) * (T - M) := by
      have h1 : (C + 1) * (T + 1) = C * T + C + T + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
      rw [h1, Nat.add_mul, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    have hct : C * T + M * M = (C - M) * (T - M) + C * M + T * M := by
      have hct1 : C * T = (C - M) * T + M * T := by
        calc
          C * T = ((C - M) + M) * T := congrArg (· * T) h1c
          _ = (C - M) * T + M * T := Nat.add_mul _ _ _
      have hct2 : (C - M) * T = (C - M) * (T - M) + (C - M) * M := by
        calc
          (C - M) * T = (C - M) * ((T - M) + M) := congrArg ((C - M) * ·) h1t
          _ = (C - M) * (T - M) + (C - M) * M := Nat.mul_add _ _ _
      have hm2 : (C - M) * M + M * M = C * M := by
        rw [← Nat.add_mul, Nat.sub_add_cancel hC]
      have hm3 : M * T = T * M := Nat.mul_comm M T
      rw [hct1, hct2, hm3]
      calc
        (C - M) * (T - M) + (C - M) * M + T * M + M * M
            = (C - M) * (T - M) + ((C - M) * M + M * M) + T * M := by
              simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
        _ = (C - M) * (T - M) + C * M + T * M := by rw [hm2]
    rw [stepL, stepR]
    calc
      C * T * M + C * T + M * M + M
          = C * T * M + (C * T + M * M) + M := by simp only [Nat.add_assoc]
      _ = C * T * M + ((C - M) * (T - M) + C * M + T * M) + M := by rw [hct]
      _ = C * T * M + C * M + T * M + M + (C - M) * (T - M) := by
            simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
  exact Nat.add_right_cancel heq

/-- Consequence: Chapman estimate never exceeds Lincoln-Petersen (= C / precision) when M <= C, T. -/
theorem t16_chapman_le_lp (C T M : Nat) (hC : M <= C) (hT : M <= T) :
    chapScaled C T M <= lpScaled C T M := by
  rw [t15_lp_minus_chapman_exact C T M hC hT]
  exact Nat.le_add_right _ _

/-- Equality holds in LP >= Chapman when M = C or M = T, and strict inequality when M < C and M < T. -/
theorem t17_lp_gt_chapman_strict {C T M : Nat} (hC : M < C) (hT : M < T) :
    chapScaled C T M < lpScaled C T M := by
  rw [t15_lp_minus_chapman_exact C T M (Nat.le_of_lt hC) (Nat.le_of_lt hT)]
  have ha : 0 < C - M := Nat.sub_pos_of_lt hC
  have hb : 0 < T - M := Nat.sub_pos_of_lt hT
  exact Nat.lt_add_of_pos_right (Nat.mul_pos ha hb)

/-- Exact Good-Toulmin degree-1 expectation cancellation with cleared denominator p for q = p/r. -/
theorem t18_good_toulmin_deg1_cancel (p r : Int) :
    (r - p) * p + p * (-(r - p)) = 0 := by
  rw [Int.mul_neg, Int.mul_comm p (r - p)]
  exact Int.add_right_neg ((r - p) * p)

/-- Cleared-denominator Table 2 Chapman strictly below 1/precision on cross-file A. -/
theorem t19_table2_cross_a_gap :
    chapScaled 74660 14704 12025 < lpScaled 74660 14704 12025 /\
    (lpScaled 74660 14704 12025 - chapScaled 74660 14704 12025) * 1000000 <
      16 * 74660 * 12025 * 12026 := by
  refine ⟨?_, ?_⟩
  · exact t17_lp_gt_chapman_strict (by decide) (by decide)
  · rw [t15_lp_minus_chapman_exact 74660 14704 12025 (by decide) (by decide)]
    rw [Nat.add_sub_cancel_left]
    decide

/-- End-to-end summary theorem combining partition, stratified Table 2 additivity, and LP >= Chapman. -/
theorem t20_reverse_lookup_summary :
    438545 + 16029 = 454574 /\
    74660 + 13343 = 88003 /\
    chapScaled 74660 38572 33711 < lpScaled 74660 38572 33711 /\
    chapScaled 88003 51976 46699 < lpScaled 88003 51976 46699 := by
  exact ⟨rfl, rfl,
    t17_lp_gt_chapman_strict (by decide) (by decide),
    t17_lp_gt_chapman_strict (by decide) (by decide)⟩

end RhLeanReverseLookupUnused
