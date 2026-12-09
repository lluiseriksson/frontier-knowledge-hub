/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10984
  Zhou et al. — NavRelay Monotone Stage Transitions & Return-Trigger Envelope
  (20 theorems, Init-only).
-/

namespace NavRelayStageTransition

def indTrig (cond : Bool) : Nat := if cond then 1 else 0

def stageNext (k : Nat) (complete verif : Bool) : Nat :=
  k + indTrig (complete && verif)

def stageTrace (k0 : Nat) : List (Bool × Bool) -> Nat
  | [] => k0
  | (c, v) :: rest => stageTrace (stageNext k0 c v) rest

def retTrigger (budget cap : Int) (chi : Bool) : Bool :=
  decide (cap <= budget) || chi

theorem indTrig_le_one (cond : Bool) : indTrig cond <= 1 := by
  cases cond
  · exact Nat.zero_le 1
  · exact Nat.le_refl 1

theorem indTrig_true : indTrig true = 1 := rfl

theorem indTrig_false : indTrig false = 0 := rfl

theorem stageNext_ge (k : Nat) (c v : Bool) : k <= stageNext k c v :=
  Nat.le_add_right k (indTrig (c && v))

theorem stageNext_le_succ (k : Nat) (c v : Bool) : stageNext k c v <= k + 1 :=
  Nat.add_le_add_left (indTrig_le_one (c && v)) k

theorem stageNext_false_left (k : Nat) (v : Bool) : stageNext k false v = k := by
  unfold stageNext
  rw [Bool.false_and, indTrig_false, Nat.add_zero]

theorem stageNext_false_right (k : Nat) (c : Bool) : stageNext k c false = k := by
  unfold stageNext
  rw [Bool.and_false, indTrig_false, Nat.add_zero]

theorem stageNext_both_true (k : Nat) : stageNext k true true = k + 1 := rfl

theorem stageNext_mono_k {k1 k2 : Nat} (hk : k1 <= k2) (c v : Bool) :
    stageNext k1 c v <= stageNext k2 c v :=
  Nat.add_le_add_right hk (indTrig (c && v))

theorem stageTrace_nil (k0 : Nat) : stageTrace k0 [] = k0 := rfl

theorem stageTrace_cons (k0 : Nat) (c v : Bool) (xs : List (Bool × Bool)) :
    stageTrace k0 ((c, v) :: xs) = stageTrace (stageNext k0 c v) xs := rfl

theorem stageTrace_ge (xs : List (Bool × Bool)) (k0 : Nat) :
    k0 <= stageTrace k0 xs := by
  induction xs generalizing k0 with
  | nil => exact Nat.le_refl k0
  | cons p rest ih => exact Nat.le_trans (stageNext_ge k0 p.1 p.2) (ih (stageNext k0 p.1 p.2))

theorem stageTrace_le_len (xs : List (Bool × Bool)) (k0 : Nat) :
    stageTrace k0 xs <= k0 + xs.length := by
  induction xs generalizing k0 with
  | nil => exact Nat.le_refl k0
  | cons p rest ih =>
    have h1 := ih (stageNext k0 p.1 p.2)
    have h2 : stageNext k0 p.1 p.2 + rest.length <= (k0 + 1) + rest.length :=
      Nat.add_le_add_right (stageNext_le_succ k0 p.1 p.2) rest.length
    have hlen : ((p :: rest).length) = rest.length + 1 := rfl
    rw [stageTrace_cons, hlen]
    rw [Nat.add_assoc k0 1 rest.length, Nat.add_comm 1 rest.length, <- Nat.add_assoc k0 rest.length 1] at h2
    exact Nat.le_trans h1 h2

theorem stageTrace_mono_k (xs : List (Bool × Bool)) {k1 k2 : Nat} (hk : k1 <= k2) :
    stageTrace k1 xs <= stageTrace k2 xs := by
  induction xs generalizing k1 k2 with
  | nil => exact hk
  | cons p rest ih => exact ih (stageNext_mono_k hk p.1 p.2)

theorem stageTrace_append (xs ys : List (Bool × Bool)) (k0 : Nat) :
    stageTrace k0 (xs ++ ys) = stageTrace (stageTrace k0 xs) ys := by
  induction xs generalizing k0 with
  | nil => rfl
  | cons p rest ih => exact ih (stageNext k0 p.1 p.2)

theorem retTrigger_chi_true (budget cap : Int) : retTrigger budget cap true = true := by
  unfold retTrigger
  exact Bool.or_true (decide (cap <= budget))

theorem retTrigger_budget_reached {budget cap : Int} (hb : cap <= budget) (chi : Bool) :
    retTrigger budget cap chi = true := by
  unfold retTrigger
  have hd : decide (cap <= budget) = true := decide_eq_true hb
  rw [hd, Bool.true_or]

theorem stageNext_comm_flags (k : Nat) (c v : Bool) : stageNext k v c = stageNext k c v := by
  unfold stageNext
  rw [Bool.and_comm v c]

theorem indTrig_and_le_left (a b : Bool) : indTrig (a && b) <= indTrig a := by
  cases a
  · rw [Bool.false_and]; exact Nat.le_refl 0
  · rw [Bool.true_and]; exact indTrig_le_one b

theorem stageTrace_all_true (n k0 : Nat) :
    stageTrace k0 (List.replicate n (true, true)) = k0 + n := by
  induction n generalizing k0 with
  | zero => rfl
  | succ m ih =>
    rw [List.replicate_succ, stageTrace_cons, stageNext_both_true, ih (k0 + 1)]
    rw [Nat.add_assoc k0 1 m, Nat.add_comm 1 m]

end NavRelayStageTransition
