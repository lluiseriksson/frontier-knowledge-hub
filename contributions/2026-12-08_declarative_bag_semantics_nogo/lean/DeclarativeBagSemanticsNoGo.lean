namespace DeclarativeBagSemanticsNoGo

/-- Multiset additive union `a + b`. -/
def bagAdd (a b : Nat) : Nat := a + b

/-- Multiset intersection `min(a, b)`. -/
def bagInter (a b : Nat) : Nat := Nat.min a b

/-- Multiset max-union `max(a, b)`. -/
def bagMaxUnion (a b : Nat) : Nat := Nat.max a b

/-- Multiset difference `a - b` (monus). -/
def bagDiff (a b : Nat) : Nat := a - b

theorem bagAdd_comm (a b : Nat) : bagAdd a b = bagAdd b a :=
  Nat.add_comm a b

theorem bagInter_comm (a b : Nat) : bagInter a b = bagInter b a :=
  Nat.min_comm a b

theorem bagMaxUnion_comm (a b : Nat) : bagMaxUnion a b = bagMaxUnion b a :=
  Nat.max_comm a b

theorem bagInter_add_bagDiff (a b : Nat) : bagInter a b + bagDiff a b = a := by
  dsimp [bagInter, bagDiff]
  if h : a <= b then
    have hm : Nat.min a b = a := Nat.min_eq_left h
    have hd : a - b = 0 := Nat.sub_eq_zero_of_le h
    rw [hm, hd, Nat.add_zero]
  else
    have hgt : b < a := Nat.lt_of_not_le h
    have hle : b <= a := Nat.le_of_lt hgt
    have hm : Nat.min a b = b := Nat.min_eq_right hle
    rw [hm]
    exact Nat.add_sub_of_le hle

theorem bagInter_add_bagMaxUnion (a b : Nat) :
    bagInter a b + bagMaxUnion a b = bagAdd a b := by
  dsimp [bagInter, bagMaxUnion, bagAdd]
  if h : a <= b then
    have hm : Nat.min a b = a := Nat.min_eq_left h
    have hx : Nat.max a b = b := Nat.max_eq_right h
    rw [hm, hx]
  else
    have hle : b <= a := Nat.le_of_lt (Nat.lt_of_not_le h)
    have hm : Nat.min a b = b := Nat.min_eq_right hle
    have hx : Nat.max a b = a := Nat.max_eq_left hle
    rw [hm, hx, Nat.add_comm b a]

theorem bagInter_dist_bagAdd_counterexample :
    bagInter 1 (bagAdd 1 1) < bagInter 1 1 + bagInter 1 1 := by
  decide

theorem bagInter_idempotent (a : Nat) : bagInter a a = a :=
  Nat.min_self a

theorem bagMaxUnion_idempotent (a : Nat) : bagMaxUnion a a = a :=
  Nat.max_self a

theorem bagDiff_self_zero (a : Nat) : bagDiff a a = 0 :=
  Nat.sub_self a

theorem bagDiff_after_add (a b : Nat) : bagDiff (bagAdd a b) b = a := by
  dsimp [bagDiff, bagAdd]
  exact Nat.add_sub_cancel a b

theorem bagInter_le_left (a b : Nat) : bagInter a b <= a :=
  Nat.min_le_left a b

theorem bagInter_le_right (a b : Nat) : bagInter a b <= b :=
  Nat.min_le_right a b

theorem deMorgan_max_fails_additive :
    3 - bagInter 1 1 = 2 /\ bagAdd (3 - 1) (3 - 1) = 4 := by
  decide

theorem deMorgan_max_holds_concrete :
    3 - bagInter 1 2 = bagMaxUnion (3 - 1) (3 - 2) := by
  decide

theorem join_product_monotone {r1 r2 s1 s2 : Nat} (hr : r1 <= r2) (hs : s1 <= s2) :
    r1 * s1 <= r2 * s2 := Nat.mul_le_mul hr hs

theorem boolean_collapse_min_mul (b1 b2 : Nat) (h1 : b1 <= 1) (_h2 : b2 <= 1) :
    bagInter b1 b2 <= 1 := Nat.le_trans (Nat.min_le_left b1 b2) h1

theorem additive_union_cancel_left {a b c : Nat} (h : bagAdd c a = bagAdd c b) : a = b :=
  Nat.add_left_cancel h

theorem trc_diff_monotone {a1 a2 b : Nat} (h : a1 <= a2) :
    bagDiff a1 b <= bagDiff a2 b := Nat.sub_le_sub_right h b

theorem submodular_bag_diff_nonneg (a b : Nat) : 0 <= bagDiff a b :=
  Nat.zero_le (bagDiff a b)

theorem bagInter_assoc (a b c : Nat) :
    bagInter (bagInter a b) c = bagInter a (bagInter b c) :=
  Nat.min_assoc a b c

end DeclarativeBagSemanticsNoGo
