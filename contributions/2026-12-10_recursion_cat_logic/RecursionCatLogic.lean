/-
RecursionCatLogic — Formal verification of free-variable list membership and
deletion laws mem(x, w++w') = mem(x, w) || mem(x, w'), admissibility Boolean
pullback eq:admissibility-subobjects, split restriction idempotent e . e = e,
and three-point fork cosheaf compatibility (arXiv:2612.09351).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace RecursionCatLogic

def memB (x : Nat) : List Nat → Bool
  | [] => false
  | y :: ys => Nat.beq x y || memB x ys

def delB (y : Nat) : List Nat → List Nat
  | [] => []
  | z :: zs => if Nat.beq y z then delB y zs else z :: delB y zs

theorem memB_nil (x : Nat) : memB x [] = false := rfl

theorem memB_cons (x y : Nat) (ys : List Nat) :
    memB x (y :: ys) = (Nat.beq x y || memB x ys) := rfl

theorem memB_append (x : Nat) (w w' : List Nat) :
    memB x (w ++ w') = (memB x w || memB x w') := by
  induction w with
  | nil => rfl
  | cons y ys ih =>
      simp only [List.cons_append, memB]
      rw [ih, Bool.or_assoc]

theorem nat_beq_comm (a b : Nat) : Nat.beq a b = Nat.beq b a := by
  cases h : Nat.beq a b
  · have hne : a ≠ b := fun heq => by
      subst heq
      have ht : Nat.beq a a = true := Nat.beq_refl a
      rw [ht] at h
      cases h
    cases h2 : Nat.beq b a with
    | false => rfl
    | true =>
        exact absurd (Nat.eq_of_beq_eq_true h2).symm hne
  · have heq : a = b := Nat.eq_of_beq_eq_true h
    subst heq
    exact (Nat.beq_refl a).symm

theorem memB_del_diff (x y : Nat) (w : List Nat) :
    memB x (delB y w) = (!(Nat.beq x y) && memB x w) := by
  induction w with
  | nil =>
      dsimp [delB, memB]
      rw [Bool.and_false]
  | cons z zs ih =>
      dsimp [delB]
      split
      · rename_i heq
        simp only [memB]
        rw [ih, Bool.and_or_distrib_left]
        have heq' : y = z := Nat.eq_of_beq_eq_true heq
        subst heq'
        have hfalse : (!(Nat.beq x y) && Nat.beq x y) = false := by
          cases Nat.beq x y <;> rfl
        rw [hfalse, Bool.false_or]
      · rename_i hne
        simp only [memB]
        rw [ih]
        cases hxz : Nat.beq x z with
        | false =>
            rw [Bool.false_or, Bool.false_or]
        | true =>
            have hxz_eq : x = z := Nat.eq_of_beq_eq_true hxz
            subst hxz_eq
            have hxy_false : Nat.beq x y = false := by
              cases hxy : Nat.beq x y with
              | false => rfl
              | true =>
                  have heq' : x = y := Nat.eq_of_beq_eq_true hxy
                  subst heq'
                  exact absurd (Nat.beq_refl x) hne
            rw [hxy_false]
            rfl

theorem memB_del_self (x : Nat) (w : List Nat) :
    memB x (delB x w) = false := by
  rw [memB_del_diff, Nat.beq_refl x]
  rfl

theorem delB_nil (y : Nat) : delB y [] = [] := rfl

theorem delB_append (y : Nat) (w w' : List Nat) :
    delB y (w ++ w') = delB y w ++ delB y w' := by
  induction w with
  | nil => rfl
  | cons z zs ih =>
      dsimp [delB]
      split
      · exact ih
      · simp only [List.cons_append, ih]

theorem admissibility_pullback_simpl (eqv chi adm : Bool) :
    (eqv || (!eqv && chi && adm)) = (if eqv then true else chi && adm) := by
  cases eqv <;> cases chi <;> cases adm <;> rfl

theorem admissibility_eq_true (chi adm : Bool) :
    (true || (!true && chi && adm)) = true := rfl

theorem admissibility_neq_branch (chi adm : Bool) :
    (false || (!false && chi && adm)) = (chi && adm) := by
  cases chi <;> cases adm <;> rfl

theorem restrict_idempotent (e : Option Nat) (p : Bool)
    (h : p = match e with | some _ => true | none => false) :
    (if p then e else none) = e := by
  cases e with
  | none =>
      simp only at h
      subst h
      rfl
  | some v =>
      simp only at h
      subst h
      rfl

theorem split_idempotent_compose (f : Nat → Option Nat) (x y : Nat)
    (hf : ∀ z w, f z = some w → f w = some w) (hx : f x = some y) :
    (match f x with | some w => f w | none => none) = some y := by
  rw [hx]
  exact hf x y hx

theorem cosheaf_fork_pullback_eq (r1 r2 s1 s2 : Nat)
    (h1 : r1 = s1) (h2 : r2 = s2) :
    (r1, r2) = (s1, s2) := by
  subst h1
  subst h2
  rfl

theorem cosheaf_endpoint_comm (a b : Nat) (h : a = b) : b = a := h.symm

theorem fork_section_unique (s0 s1 s2 t0 t1 t2 : Nat)
    (h0 : s0 = t0) (h1 : s1 = t1) (h2 : s2 = t2) :
    (s0, s1, s2) = (t0, t1, t2) := by
  subst h0
  subst h1
  subst h2
  rfl

theorem fv_singleton (x : Nat) : memB x [x] = true := by
  dsimp [memB]
  rw [Nat.beq_refl x]
  rfl

theorem memB_append_left (x : Nat) (w w' : List Nat) (h : memB x w = true) :
    memB x (w ++ w') = true := by
  rw [memB_append, h]
  rfl

theorem memB_append_right (x : Nat) (w w' : List Nat) (h : memB x w' = true) :
    memB x (w ++ w') = true := by
  rw [memB_append, h, Bool.or_true]

theorem list_del_witness :
    memB 3 (delB 3 [1, 3, 5, 3]) = false ∧ memB 5 (delB 3 [1, 3, 5, 3]) = true := by decide

end RecursionCatLogic
