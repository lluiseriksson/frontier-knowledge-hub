/-!
Exact Init-only constructive mechanization of ForNo stack-counter reversible primitives:
inductive definitions of pop_n and push_n over (List Nat × Nat), complete two-sided
bijection proofs (pop_n(push_n(s,c)) = (s,c) = push_n(pop_n(s,c))), and syntactic
program reversal involution (arXiv:2612.09705).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace ForNoReversibleBijections

def spopPair (n : Nat) (s : List Nat) (c : Nat) : List Nat × Nat :=
  match s, c with
  | [], 0 => ([], 1)
  | x :: xs, 0 => if x = n then (xs, 0) else (x :: xs, 1)
  | [], c + 1 => ([], c + 2)
  | x :: xs, c + 1 => if x = n then (x :: xs, c + 1) else (x :: xs, c + 2)

def spushPair (n : Nat) (s : List Nat) (c : Nat) : List Nat × Nat :=
  match s, c with
  | s, 0 => (n :: s, 0)
  | [], c + 1 => ([], c)
  | x :: xs, c + 1 => if x = n then (x :: xs, c + 1) else (x :: xs, c)

def spop (n : Nat) (st : List Nat × Nat) : List Nat × Nat :=
  spopPair n st.1 st.2

def spush (n : Nat) (st : List Nat × Nat) : List Nat × Nat :=
  spushPair n st.1 st.2

inductive Op where
  | skip
  | push (n : Nat)
  | pop (n : Nat)
  | seq (a b : Op)

def invertOp : Op → Op
  | .skip => .skip
  | .push n => .pop n
  | .pop n => .push n
  | .seq a b => .seq (invertOp b) (invertOp a)

def evalOp : Op → List Nat × Nat → List Nat × Nat
  | .skip, st => st
  | .push n, st => spush n st
  | .pop n, st => spop n st
  | .seq a b, st => evalOp b (evalOp a st)

theorem spop_spush_zero (n : Nat) (s : List Nat) :
    spop n (spush n (s, 0)) = (s, 0) := by
  dsimp only [spush, spop, spushPair, spopPair]
  split
  · rfl
  · contradiction

theorem spop_spush_nil_succ (n c : Nat) :
    spop n (spush n ([], c + 1)) = ([], c + 1) := by
  cases c <;> rfl

theorem spop_spush_cons_eq (n x : Nat) (xs : List Nat) (c : Nat) (hx : x = n) :
    spop n (spush n (x :: xs, c + 1)) = (x :: xs, c + 1) := by
  dsimp only [spush, spushPair]
  have h1 : (if x = n then (x :: xs, c + 1) else (x :: xs, c)) = (x :: xs, c + 1) := by
    split
    · rfl
    · contradiction
  rw [h1]
  dsimp only [spop, spopPair]
  split
  · rfl
  · contradiction

theorem spop_spush_cons_ne (n x : Nat) (xs : List Nat) (c : Nat) (hx : x ≠ n) :
    spop n (spush n (x :: xs, c + 1)) = (x :: xs, c + 1) := by
  dsimp only [spush, spushPair]
  have h1 : (if x = n then (x :: xs, c + 1) else (x :: xs, c)) = (x :: xs, c) := by
    split
    · contradiction
    · rfl
  rw [h1]
  cases c with
  | zero =>
    dsimp only [spop, spopPair]
    split
    · contradiction
    · rfl
  | succ k =>
    dsimp only [spop, spopPair]
    split
    · contradiction
    · rfl

theorem spop_spush_inverse (n : Nat) (st : List Nat × Nat) :
    spop n (spush n st) = st := by
  rcases st with ⟨s, c⟩
  cases c with
  | zero => exact spop_spush_zero n s
  | succ k =>
    cases s with
    | nil => exact spop_spush_nil_succ n k
    | cons x xs =>
      cases Nat.decEq x n with
      | isTrue hx => exact spop_spush_cons_eq n x xs k hx
      | isFalse hx => exact spop_spush_cons_ne n x xs k hx

theorem spush_spop_nil_zero (n : Nat) :
    spush n (spop n ([], 0)) = ([], 0) := rfl

theorem spush_spop_cons_zero_eq (n x : Nat) (xs : List Nat) (hx : x = n) :
    spush n (spop n (x :: xs, 0)) = (x :: xs, 0) := by
  dsimp only [spop, spopPair]
  have h1 : (if x = n then (xs, 0) else (x :: xs, 1)) = (xs, 0) := by
    split
    · rfl
    · contradiction
  rw [h1, hx]
  rfl

theorem spush_spop_cons_zero_ne (n x : Nat) (xs : List Nat) (hx : x ≠ n) :
    spush n (spop n (x :: xs, 0)) = (x :: xs, 0) := by
  dsimp only [spop, spopPair]
  have h1 : (if x = n then (xs, 0) else (x :: xs, 1)) = (x :: xs, 1) := by
    split
    · contradiction
    · rfl
  rw [h1]
  dsimp only [spush, spushPair]
  split
  · contradiction
  · rfl

theorem spush_spop_nil_succ (n c : Nat) :
    spush n (spop n ([], c + 1)) = ([], c + 1) := rfl

theorem spush_spop_cons_succ_eq (n x : Nat) (xs : List Nat) (c : Nat) (hx : x = n) :
    spush n (spop n (x :: xs, c + 1)) = (x :: xs, c + 1) := by
  dsimp only [spop, spopPair]
  have h1 : (if x = n then (x :: xs, c + 1) else (x :: xs, c + 2)) = (x :: xs, c + 1) := by
    split
    · rfl
    · contradiction
  rw [h1]
  dsimp only [spush, spushPair]
  split
  · rfl
  · contradiction

theorem spush_spop_cons_succ_ne (n x : Nat) (xs : List Nat) (c : Nat) (hx : x ≠ n) :
    spush n (spop n (x :: xs, c + 1)) = (x :: xs, c + 1) := by
  dsimp only [spop, spopPair]
  have h1 : (if x = n then (x :: xs, c + 1) else (x :: xs, c + 2)) = (x :: xs, c + 2) := by
    split
    · contradiction
    · rfl
  rw [h1]
  dsimp only [spush, spushPair]
  split
  · contradiction
  · rfl

theorem spush_spop_inverse (n : Nat) (st : List Nat × Nat) :
    spush n (spop n st) = st := by
  rcases st with ⟨s, c⟩
  cases c with
  | zero =>
    cases s with
    | nil => exact spush_spop_nil_zero n
    | cons x xs =>
      cases Nat.decEq x n with
      | isTrue hx => exact spush_spop_cons_zero_eq n x xs hx
      | isFalse hx => exact spush_spop_cons_zero_ne n x xs hx
  | succ k =>
    cases s with
    | nil => exact spush_spop_nil_succ n k
    | cons x xs =>
      cases Nat.decEq x n with
      | isTrue hx => exact spush_spop_cons_succ_eq n x xs k hx
      | isFalse hx => exact spush_spop_cons_succ_ne n x xs k hx

theorem invert_op_involutive (p : Op) :
    invertOp (invertOp p) = p := by
  induction p with
  | skip => rfl
  | push n => rfl
  | pop n => rfl
  | seq a b iha ihb =>
    dsimp only [invertOp]
    rw [iha, ihb]

theorem eval_op_invert_apply (p : Op) (st : List Nat × Nat) :
    evalOp (invertOp p) (evalOp p st) = st := by
  induction p generalizing st with
  | skip => rfl
  | push n => exact spop_spush_inverse n st
  | pop n => exact spush_spop_inverse n st
  | seq a b iha ihb =>
    dsimp only [invertOp, evalOp]
    rw [ihb (evalOp a st), iha st]

theorem eval_op_seq_invert_left (p : Op) (st : List Nat × Nat) :
    evalOp (.seq p (invertOp p)) st = st :=
  eval_op_invert_apply p st

theorem eval_op_seq_invert_right (p : Op) (st : List Nat × Nat) :
    evalOp (.seq (invertOp p) p) st = st := by
  have h := eval_op_invert_apply (invertOp p) st
  rw [invert_op_involutive] at h
  exact h

theorem push_always_clears_zero_counter (n : Nat) (s : List Nat) :
    (spush n (s, 0)).2 = 0 := rfl

theorem pop_empty_increments_counter (n c : Nat) :
    spop n ([], c) = ([], c + 1) := by
  cases c <;> rfl

theorem push_head_injective_on_empty_cnt (n : Nat) (s1 s2 : List Nat)
    (h : spush n (s1, 0) = spush n (s2, 0)) :
    s1 = s2 := by
  have hs := congrArg (fun p => spop n p) h
  rw [spop_spush_zero, spop_spush_zero] at hs
  exact congrArg Prod.fst hs

theorem witness_pop_alignment_examples :
    spop 0 ([0, 1], 0) = ([1], 0) ∧ spop 0 ([1], 0) = ([1], 1) :=
  ⟨rfl, rfl⟩

end ForNoReversibleBijections
