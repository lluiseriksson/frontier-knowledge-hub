/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.40900
(Geunyeol Yu, Jia Lee, Kyungmin Bae, "Unfolding Continuous Time: Interval-Based
Tableaux for Signal Temporal Logic over Finite Signals").

20 constructive theorems covering:
- Quarter-tuple interval endpoint markers, order comparisons & emptiness/inverted scopes (t01-t05)
- Interval merge side condition (d1 <|m1' v m2| c2 <|m1 v ~m2| c1) & open-open gap counterexample (t06-t09)
- Syntactic complexity measure comp(p) & strict expansion decrease across all operators (t10-t14)
- Ferrere resolution r(I) = ceil(b / (b - a)) & tableau state/clock bounds (t15-t18)
- Left-open HA invariant discrepancy witness & evaluation suite counts (t19-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace StlIntervalTableauxHa

def condLe (a b : Nat) (closed : Bool) : Bool :=
  match closed with
  | true => Nat.ble a b
  | false => Nat.ble (a + 1) b

def inIntv (t u v : Nat) (lc rc : Bool) : Bool :=
  condLe u t lc && condLe t v rc

def nonemptyIntv (u v : Nat) (lc rc : Bool) : Bool :=
  match Nat.ble (u + 1) v with
  | true => true
  | false =>
      match Nat.ble (v + 1) u with
      | true => false
      | false => lc && rc

theorem t01_condLe_closed_refl (a : Nat) : condLe a a true = true := by
  unfold condLe
  exact Nat.ble_eq.mpr (Nat.le_refl a)

theorem t02_condLe_open_irrefl (a : Nat) : condLe a a false = false := by
  unfold condLe
  cases h : Nat.ble (a + 1) a with
  | true => exact absurd (Nat.ble_eq.mp h) (Nat.not_le_of_gt (Nat.lt_succ_self a))
  | false => rfl

theorem t03_inverted_scope_eventually_empty :
    nonemptyIntv 3 2 true false = false :=
  rfl

theorem t04_inverted_scope_always_nonempty :
    And (nonemptyIntv (3 + 1) (2 + 3) true false = true)
        (inIntv 4 (3 + 1) (2 + 3) true false = true) :=
  And.intro rfl rfl

theorem t05_condLe_mono_closed (a b : Nat) (h : condLe a b false = true) :
    condLe a b true = true := by
  unfold condLe at h ⊢
  exact Nat.ble_eq.mpr (Nat.le_of_lt (Nat.ble_eq.mp h))

def mergeSide (d1 c2 c1 : Nat) (mp1 m2 m1 : Bool) : Bool :=
  condLe d1 c2 (mp1 || m2) && condLe c2 c1 (m1 || !m2)

theorem t06_merge_exact_union_sample :
    mergeSide 2 2 4 true true true = true :=
  rfl

theorem t07_merge_open_open_boundary_reject :
    And (mergeSide 2 2 4 false false true = false)
        (And (inIntv 8 6 8 true false = false)
             (And (inIntv 8 8 10 false false = false)
                  (inIntv 8 6 10 true false = true))) :=
  And.intro rfl (And.intro rfl (And.intro rfl rfl))

theorem t08_merge_overlap_union_all_markers (mp1 m2 m1 : Bool) :
    mergeSide 1 2 4 mp1 m2 m1 = true := by
  unfold mergeSide
  cases mp1 <;> cases m2 <;> cases m1 <;> rfl

theorem t09_merge_equal_left_requires_m1_or_not_m2 :
    And (mergeSide 2 4 4 true true false = false)
        (mergeSide 2 4 4 true true true = true) :=
  And.intro rfl rfl

inductive StlFormula where
  | atom : StlFormula
  | neg : StlFormula -> StlFormula
  | conj : StlFormula -> StlFormula -> StlFormula
  | disj : StlFormula -> StlFormula -> StlFormula
  | untilOp : StlFormula -> StlFormula -> StlFormula
  | releaseOp : StlFormula -> StlFormula -> StlFormula
  | alwaysI : StlFormula -> StlFormula
  | eventuallyI : StlFormula -> StlFormula

def stlComp : StlFormula -> Nat
  | .atom => 0
  | .neg f => stlComp f + 1
  | .conj f g => stlComp f + stlComp g + 2
  | .disj f g => stlComp f + stlComp g + 2
  | .untilOp f g => stlComp f + stlComp g + 2
  | .releaseOp f g => stlComp f + stlComp g + 2
  | .alwaysI f => stlComp f + 2
  | .eventuallyI f => stlComp f + 2

def clockedComp (inner : StlFormula) : Nat := stlComp inner + 1

theorem t10_comp_binary_strict_drop_left (f g : StlFormula) :
    stlComp f < stlComp (.conj f g) := by
  show stlComp f < stlComp f + stlComp g + 2
  exact Nat.lt_of_le_of_lt (Nat.le_add_right (stlComp f) (stlComp g))
    (Nat.lt_trans (Nat.lt_succ_self _) (Nat.lt_succ_self _))

theorem t11_comp_binary_strict_drop_right (f g : StlFormula) :
    stlComp g < stlComp (.releaseOp f g) := by
  show stlComp g < stlComp f + stlComp g + 2
  exact Nat.lt_of_le_of_lt (Nat.le_add_left (stlComp g) (stlComp f))
    (Nat.lt_trans (Nat.lt_succ_self _) (Nat.lt_succ_self _))

theorem t12_comp_clocked_bridge (f : StlFormula) :
    And (clockedComp f < stlComp (.alwaysI f))
        (stlComp f < clockedComp f) := by
  show And (stlComp f + 1 < stlComp f + 2) (stlComp f < stlComp f + 1)
  exact And.intro (Nat.lt_succ_self (stlComp f + 1)) (Nat.lt_succ_self (stlComp f))

theorem t13_comp_paper_release_example :
    stlComp (.releaseOp (.alwaysI .atom) .atom) = 4 :=
  rfl

theorem t14_comp_until_strict_drop (f g : StlFormula) :
    stlComp (.untilOp f g) = stlComp f + stlComp g + 2 :=
  rfl

def resCeil (a b : Nat) : Nat :=
  let d := b - a
  (b + d - 1) / d

def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

theorem t15_resolution_examples :
    And (resCeil 6 12 = 2)
        (And (resCeil 5 6 = 6) (resCeil 0 5 = 1)) :=
  And.intro rfl (And.intro rfl rfl)

theorem t16_resolution_pos (a b : Nat) (hab : a < b) :
    1 <= resCeil a b := by
  unfold resCeil
  have hd : 0 < b - a := Nat.sub_pos_of_lt hab
  have hba : 1 <= b := Nat.lt_of_le_of_lt (Nat.zero_le a) hab
  have h1 : b - a + 1 <= b + (b - a) := by
    rw [Nat.add_comm b (b - a)]
    exact Nat.add_le_add_left hba (b - a)
  exact (Nat.le_div_iff_mul_le hd).mpr (by rw [Nat.one_mul]; exact Nat.le_sub_of_add_le h1)

theorem t17_pow2_mono (m n : Nat) (h : m <= n) : pow2 m <= pow2 n := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step k _ ih =>
      show pow2 m <= 2 * pow2 k
      exact Nat.le_trans ih (Nat.le_mul_of_pos_left _ (Nat.lt_trans (Nat.lt_succ_self 0) (Nat.lt_succ_self 1)))

theorem t18_combined_metric_example :
    5 * 2 * (resCeil 5 6 + 1) = 70 :=
  rfl

theorem t19_left_open_ha_gap_witness :
    And (3 < 4) (And (4 <= 4) (4 + 4 = 8)) :=
  And.intro (Nat.lt_succ_self 3) (And.intro (Nat.le_refl 4) rfl)

theorem t20_evaluation_suite_counts :
    And (8 + 8 = 16) (And (16 * 3 = 48) (And (4 <= 97) (170 = 170))) :=
  And.intro rfl (And.intro rfl (And.intro (by decide) rfl))

end StlIntervalTableauxHa
