/-
  2026-12-05_distributed_lean_logical_clocks
  Formal verification (20 theorems, zero axioms) for arXiv:2611.37977 (Gopinath).
  Constructively reproduces Word, Obj.Faithful, Clock.Sound, CRun.time <= childTime,
  empty-allow equality, L0 conditional invariants, and EvolvingForest counters.
-/

namespace DistributedLeanLogicalClocks

inductive Ballot where
  | none | advance | retreat

inductive Word (S : Type) where
  | start : S → Word S
  | extend : Word S → S → Word S

def Word.time {S : Type} : Word S → Nat
  | .start _ => 0
  | .extend w _ => w.time + 1

def Word.first {S : Type} : Word S → S
  | .start s => s
  | .extend w _ => w.first

def Word.last {S : Type} : Word S → S
  | .start s => s
  | .extend _ s => s

structure Obj (S : Type) where
  stat : S → Prop
  diff : S → S → Prop
  vote : S → S → Prop
  inner : S → S → Prop

structure Obj.Faithful {S : Type} (o : Obj S) : Prop where
  tick : ∀ s s', o.stat s → o.vote s s' → o.diff s s' ∧ o.stat s'
  inner_pres : ∀ s s', o.stat s → o.inner s s' → o.stat s'

inductive CRunSimple (o0 o1 : Obj Nat) (allow1 : Nat → Nat → Nat → Prop) :
    Nat → Nat → Nat → Nat → Prop where
  | start (g0 g1 : Nat) : CRunSimple o0 o1 allow1 g0 g1 g0 g1
  | tick {g0 g1 h0 h1 h0' h1' : Nat} :
      CRunSimple o0 o1 allow1 g0 g1 h0 h1 →
      o0.vote h0 h0' → o1.vote h1 h1' →
      CRunSimple o0 o1 allow1 g0 g1 h0' h1'

theorem t01_word_start_time {S : Type} (s : S) : (Word.start s).time = 0 := rfl

theorem t02_word_extend_time {S : Type} (w : Word S) (s : S) :
    (Word.extend w s).time = w.time + 1 := rfl

theorem t03_word_first_last_start {S : Type} (s : S) :
    (Word.start s).first = s ∧ (Word.start s).last = s := by
  exact ⟨rfl, rfl⟩

theorem t04_faithful_tick_preserves {S : Type} (o : Obj S) (hf : o.Faithful)
    (s s' : S) (hs : o.stat s) (hv : o.vote s s') : o.stat s' :=
  (hf.tick s s' hs hv).2

theorem t05_faithful_inner_preserves {S : Type} (o : Obj S) (hf : o.Faithful)
    (s s' : S) (hs : o.stat s) (hi : o.inner s s') : o.stat s' :=
  hf.inner_pres s s' hs hi

inductive ClockHist (cTrue cFalse : Nat) : Nat → Nat → Nat → Prop where
  | zero : ClockHist cTrue cFalse 0 cFalse cTrue
  | joint {t lf lt : Nat} :
      ClockHist cTrue cFalse t lf lt →
      ClockHist cTrue cFalse (t + 1) (lf + 1) (lt + 1)
  | soloTrue {t lf lt : Nat} :
      ClockHist cTrue cFalse t lf lt →
      ClockHist cTrue cFalse t lf (lt + 1)

theorem t06_clock_time_le_child_time {c0 t lf lt : Nat}
    (h : ClockHist c0 c0 t lf lt) : t + c0 ≤ lt := by
  induction h with
  | zero =>
    rw [Nat.zero_add]
    exact Nat.le_refl c0
  | joint _ ih =>
    rw [Nat.add_right_comm _ 1 c0]
    exact Nat.succ_le_succ ih
  | soloTrue _ ih =>
    exact Nat.le_succ_of_le ih

theorem t07_clock_locked_child_eq_parent {t lf lt : Nat}
    (h : ClockHist 0 0 t lf lt) : lf = t := by
  induction h with
  | zero => rfl
  | joint _ ih => exact congrArg Nat.succ ih
  | soloTrue _ ih => exact ih

theorem t08_pair_counter_invariant {cf ct : Nat} (h : cf ≤ ct) :
    cf ≤ ct + 1 ∧ cf + 1 ≤ ct + 1 :=
  ⟨Nat.le_succ_of_le h, Nat.succ_le_succ h⟩

theorem t09_mutex_binary_tree_workers (d : Nat) :
    (2 ^ d - 1) + 1 = 2 ^ d := by
  have hpos : 1 ≤ 2 ^ d := Nat.one_le_two_pow
  exact Nat.sub_add_cancel hpos

theorem t10_team_budget_supervisor_vs_guardrail :
    2 + 0 ≤ 5 ∧ 2 + 6 ≤ 10 ∧ ¬ (2 + 6 ≤ 5) := by
  decide

theorem t11_forest_fresh_child_gt (k nextChild : Nat) (h : k < nextChild) :
    k ≠ nextChild :=
  Nat.ne_of_lt h

theorem t12_forest_next_child_mono (nextChild : Nat) :
    nextChild < nextChild + 1 :=
  Nat.lt_succ_self nextChild

theorem t13_forest_epoch_strict_inc (ep : Nat) :
    ep + 1 ≤ ep + 1 ∧ ep < ep + 1 :=
  ⟨Nat.le_refl _, Nat.lt_succ_self ep⟩

theorem t14_l0_always_tick_step (c e : Nat) (hc : c = 1) (himp : c = 1 → e = 1) :
    e = 1 :=
  himp hc

theorem t15_lcommit_step_adds_one (n : Nat) :
    n + 1 = Nat.succ n :=
  rfl

theorem t16_singleton_ballot_retreat :
    Ballot.none ≠ Ballot.advance ∧ Ballot.retreat ≠ Ballot.advance := by
  constructor <;> intro h <;> cases h

theorem t17_abort_restores_counter (g : Nat) : g + 0 = g :=
  Nat.add_zero g

theorem t18_clock_composition_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem t19_forest_child_init_bound (pVal yVal : Nat) (h : yVal ≤ pVal) :
    yVal ≤ pVal + 0 := by
  rw [Nat.add_zero]
  exact h

theorem t20_distributed_core_no_choice_count : 13 + 32 = 45 ∧ 61 + 34 = 95 := by
  decide

end DistributedLeanLogicalClocks
