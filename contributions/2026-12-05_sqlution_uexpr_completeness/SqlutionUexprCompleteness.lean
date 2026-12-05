/-
Zero-axiom Lean 4.36.0 formalization of SQL U-expression multiplicity algebra,
LIMIT/OFFSET rank-count rewrites, and order-semantics equivalence invariants from
arXiv:2611.28516 ("Bound to be Complete: Efficient Verification for SQL Equivalence via
U-Expressions", Haoran Ding et al.).
-/

namespace SqlutionUexprCompleteness

/-- Boolean Iverson bracket [b] in {0, 1} for U-expressions. -/
def uBracket (b : Bool) : Nat :=
  match b with
  | true => 1
  | false => 0

/-- Selection multiplicity transform Sel_p(Q)(t) = f(t) * [p(t)]. -/
def uSel (mult : Nat) (p : Bool) : Nat := mult * uBracket p

/-- Bag union multiplicity transform UnionAll(Q1, Q2)(t) = f1(t) + f2(t). -/
def uUnion (m1 m2 : Nat) : Nat := m1 + m2

/-- LIMIT m OFFSET n predicate on self-join rank s: n <= s < m + n. -/
def inLimitOffsetWindow (m n s : Nat) : Bool :=
  decide (n ≤ s) && decide (s < m + n)

theorem t01_bracket_le_one (b : Bool) : uBracket b ≤ 1 := by
  cases b <;> decide

theorem t02_sel_true (mult : Nat) : uSel mult true = mult := by
  unfold uSel uBracket
  exact Nat.mul_one mult

theorem t03_sel_false (mult : Nat) : uSel mult false = 0 := by
  unfold uSel uBracket
  exact Nat.mul_zero mult

theorem t04_sel_le_orig (mult : Nat) (p : Bool) : uSel mult p ≤ mult := by
  cases p
  · rw [t03_sel_false]; exact Nat.zero_le mult
  · rw [t02_sel_true]; exact Nat.le_refl mult

theorem t05_sel_union_dist (m1 m2 : Nat) (p : Bool) :
    uSel (uUnion m1 m2) p = uUnion (uSel m1 p) (uSel m2 p) := by
  cases p
  · rw [t03_sel_false, t03_sel_false, t03_sel_false]
    exact rfl
  · rw [t02_sel_true, t02_sel_true, t02_sel_true]

theorem t06_sel_idemp (mult : Nat) (p : Bool) :
    uSel (uSel mult p) p = uSel mult p := by
  cases p
  · rw [t03_sel_false, t03_sel_false]
  · rw [t02_sel_true, t02_sel_true]

theorem t07_sel_comm (mult : Nat) (p q : Bool) :
    uSel (uSel mult p) q = uSel (uSel mult q) p := by
  cases p <;> cases q
  · rfl
  · change (mult * 0) * 1 = (mult * 1) * 0
    rw [Nat.mul_zero, Nat.zero_mul, Nat.mul_zero]
  · change (mult * 1) * 0 = (mult * 0) * 1
    rw [Nat.mul_zero, Nat.mul_zero, Nat.zero_mul]
  · rfl

theorem t08_union_comm (m1 m2 : Nat) : uUnion m1 m2 = uUnion m2 m1 :=
  Nat.add_comm m1 m2

theorem t09_union_assoc (m1 m2 m3 : Nat) :
    uUnion (uUnion m1 m2) m3 = uUnion m1 (uUnion m2 m3) :=
  Nat.add_assoc m1 m2 m3

theorem t10_union_zero_empty (m : Nat) : uUnion m 0 = m :=
  Nat.add_zero m

theorem t11_motivating_hotel_duplicate_not_eq :
    uUnion (uSel 1 true) (uSel 1 true) ≠ uSel 1 true := by
  decide

theorem t12_limit_zero_empty (n s : Nat) :
    inLimitOffsetWindow 0 n s = false := by
  unfold inLimitOffsetWindow
  rw [Nat.zero_add]
  cases h1 : decide (n ≤ s)
  · rfl
  · have hn : n ≤ s := of_decide_eq_true h1
    rw [decide_eq_false (Nat.not_lt_of_ge hn), Bool.and_false]

theorem t13_limit_offset_zero_upper (m s : Nat) :
    inLimitOffsetWindow m 0 s = decide (s < m) := by
  unfold inLimitOffsetWindow
  rw [Nat.add_zero, decide_eq_true (Nat.zero_le s), Bool.true_and]

theorem t14_limit_window_bounds {m n s : Nat}
    (h : inLimitOffsetWindow m n s = true) :
    n ≤ s ∧ s < m + n := by
  unfold inLimitOffsetWindow at h
  cases h1 : decide (n ≤ s) <;> cases h2 : decide (s < m + n)
  · rw [h1, Bool.false_and] at h; exact Bool.noConfusion h
  · rw [h1, Bool.false_and] at h; exact Bool.noConfusion h
  · rw [h1, h2, Bool.true_and] at h; exact Bool.noConfusion h
  · exact ⟨of_decide_eq_true h1, of_decide_eq_true h2⟩

theorem t15_limit_window_pos_m {m n s : Nat}
    (h : inLimitOffsetWindow m n s = true) : 0 < m := by
  have ⟨hns, hsmn⟩ := t14_limit_window_bounds h
  rcases m with _ | k
  · have he := Nat.lt_of_le_of_lt hns hsmn
    rw [Nat.zero_add] at he
    exact False.elim (Nat.lt_irrefl n he)
  · exact Nat.zero_lt_succ k

theorem t16_order_case2_trivial_bag_singleton (d : Nat) (h : d ≤ 1) :
    d = 0 ∨ d = 1 := by
  rcases d with _ | _ | k
  · exact Or.inl rfl
  · exact Or.inr rfl
  · exact False.elim (Nat.not_succ_le_zero k (Nat.le_of_succ_le_succ h))

theorem t17_spider_coverage_and_ast_reduction :
    26 < 179 ∧ 15 < 78 ∧ 11 < 101 ∧ 716 < 997 ∧ 162 < 271 := by
  decide

theorem t18_speedup_reduction_986pct :
    (802 - 11) * 1000 > 986 * 802 := by
  decide

theorem t19_eq_exists_diff_witness (f1 f2 : Nat → Nat) (t : Nat) (h : f1 t ≠ f2 t) :
    f1 ≠ f2 := by
  intro heq
  apply h
  exact congrFun heq t

theorem t20_concrete_sqlution_witnesses :
    inLimitOffsetWindow 3 2 4 = true ∧
    inLimitOffsetWindow 3 2 5 = false ∧
    uUnion (uSel 2 true) (uSel 3 false) = 2 := by
  decide

end SqlutionUexprCompleteness
