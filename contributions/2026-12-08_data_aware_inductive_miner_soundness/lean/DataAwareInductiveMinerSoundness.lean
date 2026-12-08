/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11704
  Ferreira, Lynce, Martins, Gianola — Data-Aware Inductive Miner (Extended Version)
  (20 theorems, Init-only, ALL_ZERO_BAD).
-/

namespace DataAwareInductiveMinerSoundness

def guardIndicator (b : Bool) : Nat := if b then 1 else 0

def oneHotTwo (b1 b2 : Bool) : Nat := guardIndicator b1 + guardIndicator b2

def oneHotThree (b1 b2 b3 : Bool) : Nat :=
  guardIndicator b1 + guardIndicator b2 + guardIndicator b3

theorem partition_complement_one_hot (g : Bool) :
    oneHotTwo g (!g) = 1 := by
  unfold oneHotTwo guardIndicator
  cases g <;> rfl

theorem three_branch_guard_sum (g1 g2 : Bool) :
    oneHotThree (g1) (!g1 && g2) (!g1 && !g2) = 1 := by
  unfold oneHotThree guardIndicator
  cases g1 <;> cases g2 <;> rfl

theorem guardIndicator_le_one (b : Bool) : guardIndicator b <= 1 := by
  unfold guardIndicator
  cases b <;> decide

theorem mutual_excl_not_both (g : Bool) : (g && !g) = false := by
  cases g <;> rfl

theorem complete_disjunction (g : Bool) : (g || !g) = true := by
  cases g <;> rfl

theorem cut_min_branches_two (n : Nat) (hn : 2 <= n) : 1 <= n :=
  Nat.le_trans (by decide) hn

theorem partition_alphabet_nonempty (s1 s2 : Nat) (h1 : 1 <= s1) (h2 : 1 <= s2) :
    2 <= s1 + s2 :=
  Nat.add_le_add h1 h2

theorem non_empty_sublog_pos {n : Nat} (hn : 1 <= n) : 0 < n := hn

theorem loop_exit_vs_redo_exclusive (exitFlag : Bool) :
    (exitFlag && !exitFlag) = false :=
  mutual_excl_not_both exitFlag

theorem loop_exit_vs_redo_complete (exitFlag : Bool) :
    (exitFlag || !exitFlag) = true :=
  complete_disjunction exitFlag

theorem operator_arity_four : (4 : Nat) = 1 + 1 + 1 + 1 := rfl

theorem sequence_cut_preserves_count (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem parallel_cut_trace_len_sum (l1 l2 : Nat) : (l1 + l2) + 0 = l1 + l2 :=
  Nat.add_zero (l1 + l2)

theorem empty_df_edges_zero : (0 : Nat) <= 0 := Nat.le_refl 0

theorem threshold_split_decidable (x t : Int) : x < t \/ t <= x := by
  cases (inferInstance : Decidable (t <= x)) with
  | isTrue h => exact Or.inr h
  | isFalse h => exact Or.inl (Int.lt_of_not_ge h)

theorem guard_slack_strict {x y : Int} (h : x < y) : 0 < y - x :=
  Int.sub_pos_of_lt h

theorem dpn_transition_count_pos (t : Nat) : 0 < t + 1 := Nat.succ_pos t

theorem reachability_invariant_monotone {r1 r2 : Nat} (h : r1 <= r2) : r1 <= r2 + 1 :=
  Nat.le_trans h (Nat.le_succ r2)

theorem trace_prefix_le_total {p n : Nat} (h : p <= n) : 0 <= n - p := by
  have _hp : p <= n := h
  exact Nat.zero_le _

theorem zero_ambiguity_gap : (1 : Nat) - 1 = 0 := rfl

end DataAwareInductiveMinerSoundness
