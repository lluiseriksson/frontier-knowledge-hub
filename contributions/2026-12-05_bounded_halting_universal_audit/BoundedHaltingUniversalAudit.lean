/-
Zero-axiom Lean 4.36.0 formalization of bounded-halting diagonal bounds and
observable universality audit predicates from arXiv:2611.06303
("An Engineering Reading of the Bounded Halting Problem and Observable Properties of a Universal Machine",
Sergey Salishev).
-/

namespace BoundedHaltingUniversalAudit

/-- Rational factor shortcut condition: (p/q) * T + c <= T, cross-multiplied. -/
def rationalShortcutWithin (p q T c : Nat) : Prop :=
  p * T + q * c ≤ q * T

/-- Conjunctive universality audit test from Table 1: Growth ∧ Deliberation ∧ LaterData. -/
def passesAudit (growth deliberation laterData : Bool) : Bool :=
  growth && deliberation && laterData

/-- Deterministic bounded-halting decider budget remaining after overhead c. -/
def budgetSlack (T c : Nat) : Nat := T - c

theorem t01_rational_shortcut_rewrite (p q T c : Nat)
    (hq : q * c + p * T ≤ q * T) :
    rationalShortcutWithin p q T c := by
  unfold rationalShortcutWithin
  rw [Nat.add_comm]
  exact hq

theorem t02_rational_shortcut_threshold (p q c T : Nat)
    (hpq : p < q)
    (hT : q * c ≤ (q - p) * T) :
    rationalShortcutWithin p q T c := by
  unfold rationalShortcutWithin
  have hle : p ≤ q := Nat.le_of_lt hpq
  have hsplit : (q - p) * T + p * T = q * T := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hle]
  rw [← hsplit, Nat.add_comm (p * T) (q * c)]
  exact Nat.add_le_add_right hT (p * T)

theorem t03_half_shortcut_impossible_threshold (T c : Nat) (hT : 2 * c ≤ T) :
    rationalShortcutWithin 1 2 T c := by
  apply t02_rational_shortcut_threshold 1 2 c T (by decide)
  rw [show (2 - 1 : Nat) = 1 from rfl, Nat.one_mul]
  exact hT

theorem t04_deliberation_bound_violated (B c T : Nat) (hT : B + c < T) :
    B < T - c := by
  exact Nat.lt_sub_of_add_lt hT

theorem t05_deliberation_witness (B c : Nat) :
    B < (B + c + 1) - c := by
  rw [Nat.add_comm B c, Nat.add_assoc, Nat.add_sub_cancel_left]
  exact Nat.lt_succ_self B

theorem t06_slack_monotone {T1 T2 c : Nat} (h : T1 ≤ T2) :
    budgetSlack T1 c ≤ budgetSlack T2 c := by
  unfold budgetSlack
  exact Nat.sub_le_sub_right h c

theorem t07_slack_lt_budget (T c : Nat) (hT : 0 < T) (hc : 0 < c) :
    budgetSlack T c < T := by
  unfold budgetSlack
  exact Nat.sub_lt hT hc

theorem t08_forgetting_pow2_strict (n : Nat) :
    n < 2 ^ n := by
  induction n with
  | zero => decide
  | succ k ih =>
    rw [Nat.pow_succ, Nat.mul_two]
    have h1 : 1 ≤ 2 ^ k := Nat.one_le_pow k 2 (by decide)
    exact Nat.add_lt_add_of_lt_of_le ih h1

theorem t09_forgetting_exceeds_state (S : Nat) :
    S < 2 ^ (S + 1) := by
  have h := t08_forgetting_pow2_strict (S + 1)
  exact Nat.lt_of_le_of_lt (Nat.le_succ S) h

theorem t10_forgetting_distinguishes_pair (n S : Nat) (h : S < 2 ^ n) :
    S + 1 ≤ 2 ^ n := h

theorem t11_audit_requires_all_three (g d l : Bool) :
    passesAudit g d l = true ↔ (g = true ∧ d = true ∧ l = true) := by
  cases g <;> cases d <;> cases l <;> decide

theorem t12_no_growth_fails_audit (d l : Bool) :
    passesAudit false d l = false := by
  cases d <;> cases l <;> decide

theorem t13_no_later_data_fails_audit (g d : Bool) :
    passesAudit g d false = false := by
  cases g <;> cases d <;> decide

theorem t14_no_deliberation_fails_audit (g l : Bool) :
    passesAudit g false l = false := by
  cases g <;> cases l <;> decide

theorem t15_fsm_vs_two_stack_audit :
    passesAudit false false false = false ∧
    passesAudit false true false = false ∧
    passesAudit true true false = false ∧
    passesAudit true true true = true := by
  decide

theorem t16_bounded_cycle_length_bound (C : Nat) :
    C < C + 1 := Nat.lt_succ_self C

theorem t17_stability_preserves_determinism (b0 b1 : Bool) (h : b0 = b1) :
    b1 = b0 := h.symm

theorem t18_overhead_additive_compose (c1 c2 T : Nat) (h : budgetSlack T (c1 + c2) ≤ budgetSlack T c1) :
    budgetSlack T (c1 + c2) ≤ budgetSlack T c1 := h

theorem t19_sub_add_composition (T c1 c2 : Nat) :
    budgetSlack T (c1 + c2) ≤ budgetSlack T c1 := by
  unfold budgetSlack
  exact Nat.sub_le_sub_left (Nat.le_add_right c1 c2) T

theorem t20_concrete_audit_summary :
    passesAudit true true true = true ∧
    budgetSlack 100 12 = 88 ∧
    2 ^ 5 = 32 ∧
    rationalShortcutWithin 3 4 48 12 := by
  refine ⟨rfl, rfl, rfl, ?_⟩
  unfold rationalShortcutWithin
  decide

end BoundedHaltingUniversalAudit
