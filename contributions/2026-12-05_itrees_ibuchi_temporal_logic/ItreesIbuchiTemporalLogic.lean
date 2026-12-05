namespace ItreesIbuchiTemporalLogic

inductive CChar : Type
  | prd (tag : Nat)
  | wld
  | non
  | conj (a b : CChar)
  | disj (a b : CChar)
  | neg (a : CChar)

def evalChar (c : CChar) (ev : Nat) : Bool :=
  match c with
  | .prd t => decide (ev = t)
  | .wld => true
  | .non => false
  | .conj a b => evalChar a ev && evalChar b ev
  | .disj a b => evalChar a ev || evalChar b ev
  | .neg a => !(evalChar a ev)

def satG (c : CChar) (tr : List Nat) : Bool :=
  match tr with
  | [] => true
  | x :: xs => evalChar c x && satG c xs

def satU (r s : CChar) (tr : List Nat) : Bool :=
  match tr with
  | [] => false
  | x :: xs => evalChar s x || (evalChar r x && satU r s xs)

def satW (r s : CChar) (tr : List Nat) : Bool :=
  satU r s tr || satG r tr

theorem t01_char_wld_always_true (ev : Nat) :
    evalChar .wld ev = true :=
  rfl

theorem t02_char_non_always_false (ev : Nat) :
    evalChar .non ev = false :=
  rfl

theorem t03_char_conj_wld_right (c : CChar) (ev : Nat) :
    evalChar (.conj c .wld) ev = evalChar c ev := by
  change (evalChar c ev && true) = evalChar c ev
  exact Bool.and_true (evalChar c ev)

theorem t04_char_disj_non_right (c : CChar) (ev : Nat) :
    evalChar (.disj c .non) ev = evalChar c ev := by
  change (evalChar c ev || false) = evalChar c ev
  exact Bool.or_false (evalChar c ev)

theorem t05_char_demorgan_neg_or (a b : CChar) (ev : Nat) :
    evalChar (.neg (.disj a b)) ev = evalChar (.conj (.neg a) (.neg b)) ev := by
  change (!(evalChar a ev || evalChar b ev)) = ((!(evalChar a ev)) && (!(evalChar b ev)))
  cases evalChar a ev <;> cases evalChar b ev <;> rfl

theorem t06_char_demorgan_neg_and (a b : CChar) (ev : Nat) :
    evalChar (.neg (.conj a b)) ev = evalChar (.disj (.neg a) (.neg b)) ev := by
  change (!(evalChar a ev && evalChar b ev)) = ((!(evalChar a ev)) || (!(evalChar b ev)))
  cases evalChar a ev <;> cases evalChar b ev <;> rfl

theorem t07_char_double_neg (c : CChar) (ev : Nat) :
    evalChar (.neg (.neg c)) ev = evalChar c ev := by
  change (!(!(evalChar c ev))) = evalChar c ev
  cases evalChar c ev <;> rfl

theorem t08_satG_nil (c : CChar) :
    satG c [] = true :=
  rfl

theorem t09_satG_append (c : CChar) (t1 t2 : List Nat) :
    satG c (t1 ++ t2) = (satG c t1 && satG c t2) := by
  induction t1 with
  | nil =>
    rw [List.nil_append]
    change satG c t2 = (true && satG c t2)
    rw [Bool.true_and]
  | cons x xs ih =>
    change (evalChar c x && satG c (xs ++ t2)) = ((evalChar c x && satG c xs) && satG c t2)
    rw [ih, Bool.and_assoc]

theorem t10_satG_implies_satW (r s : CChar) (tr : List Nat) (h : satG r tr = true) :
    satW r s tr = true := by
  unfold satW
  rw [h, Bool.or_true]

theorem t11_satU_implies_satW (r s : CChar) (tr : List Nat) (h : satU r s tr = true) :
    satW r s tr = true := by
  unfold satW
  rw [h, Bool.true_or]

theorem t12_satU_nil_false (r s : CChar) :
    satU r s [] = false :=
  rfl

theorem t13_satU_head_s (r s : CChar) (x : Nat) (xs : List Nat) (hx : evalChar s x = true) :
    satU r s (x :: xs) = true := by
  change (evalChar s x || (evalChar r x && satU r s xs)) = true
  rw [hx, Bool.true_or]

theorem t14_weakening_conj_left (a b : CChar) (ev : Nat)
    (h : evalChar (.conj a b) ev = true) :
    evalChar a ev = true := by
  change (evalChar a ev && evalChar b ev) = true at h
  cases ha : evalChar a ev
  · rw [ha, Bool.false_and] at h; exact Bool.noConfusion h
  · rfl

theorem t15_weakening_conj_right (a b : CChar) (ev : Nat)
    (h : evalChar (.conj a b) ev = true) :
    evalChar b ev = true := by
  change (evalChar a ev && evalChar b ev) = true at h
  cases hb : evalChar b ev
  · rw [hb, Bool.and_false] at h; exact Bool.noConfusion h
  · rfl

theorem t16_weakening_disj_left (a b : CChar) (ev : Nat) (ha : evalChar a ev = true) :
    evalChar (.disj a b) ev = true := by
  change (evalChar a ev || evalChar b ev) = true
  rw [ha, Bool.true_or]

theorem t17_prefix_generator_ret_trivial :
    satG (.prd 1) [] = true ∧ satW (.prd 1) (.prd 2) [] = true :=
  ⟨rfl, rfl⟩

theorem t18_order_hierarchy_reachability (p q r : Nat) (h1 : p ≤ q) (h2 : q ≤ r) :
    p ≤ r :=
  Nat.le_trans h1 h2

theorem t19_guarded_prefix_step_count (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

theorem t20_concrete_ibuchi_witnesses :
    satU (.neg (.prd 2)) (.prd 2) [1, 3, 2, 4] = true ∧
    satG (.neg (.prd 2)) [1, 3, 4] = true ∧
    satW (.prd 1) (.prd 2) [1, 1, 2] = true :=
  ⟨rfl, rfl, rfl⟩

end ItreesIbuchiTemporalLogic
