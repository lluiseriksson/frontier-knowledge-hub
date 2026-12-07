namespace MathiasForcingHyperfiniteness

/-- Finite Mathias condition `(s, A)` where `s` is an ascending stem list and `A` is a reservoir predicate. -/
def allLt : List Nat -> Nat -> Bool
  | [], _ => true
  | x :: xs, m => Nat.ble (x + 1) m && allLt xs m

/-- Direct extension ordering `(s, A) <=* (s, B)` corresponds to `A ⊆ B`. -/
def SubReservoir (A B : Nat -> Bool) : Prop :=
  forall n : Nat, A n = true -> B n = true

/-- Finite-difference congruence modulo a cutoff `N` (`g =* h`). -/
def EqAbove (N : Nat) (g h : Nat -> Nat) : Prop :=
  forall n : Nat, N <= n -> g n = h n

/-- Predicate that a real `x` realizes a finite condition `(s, A)`: `s ⊆ x ⊆ s ∪ A`. -/
def Realizes (s : List Nat) (A : Nat -> Bool) (x : Nat -> Bool) : Prop :=
  (forall n : Nat, n ∈ s -> x n = true) /\
  (forall n : Nat, x n = true -> n ∈ s \/ A n = true)

/-- Pushforward of reservoir predicate along permutation `g` (via inverse `ginv`). -/
def pullRes (ginv : Nat -> Nat) (A : Nat -> Bool) : Nat -> Bool :=
  fun n => A (ginv n)

/-- Predecessor boundary `n^-` in an ascending finite window `[a, n, b]`. -/
def intervalLeft (lo n : Nat) : Nat := if Nat.ble lo n then lo else n

def intervalRight (n hi : Nat) : Nat := if Nat.ble (n + 1) hi then hi else n + 1

theorem allLt_nil (m : Nat) : allLt [] m = true := rfl

theorem allLt_mono (s : List Nat) (m1 m2 : Nat) (hm : m1 <= m2) (hs : allLt s m1 = true) :
    allLt s m2 = true := by
  induction s with
  | nil => rfl
  | cons x xs ih =>
      change (Nat.ble (x + 1) m1 && allLt xs m1) = true at hs
      change Nat.ble (x + 1) m2 && allLt xs m2 = true
      cases h1 : Nat.ble (x + 1) m1
      case false =>
        rw [h1] at hs
        cases hs
      case true =>
        rw [h1] at hs
        have htail : allLt xs m2 = true := ih hs
        have hle1 : x + 1 <= m1 := Nat.le_of_ble_eq_true h1
        have hle2 : x + 1 <= m2 := Nat.le_trans hle1 hm
        have h2 : Nat.ble (x + 1) m2 = true := Nat.ble_eq_true_of_le hle2
        rw [h2, htail]
        rfl

theorem subReservoir_refl (A : Nat -> Bool) : SubReservoir A A :=
  fun _ h => h

theorem subReservoir_trans (A B C : Nat -> Bool)
    (h1 : SubReservoir A B) (h2 : SubReservoir B C) : SubReservoir A C :=
  fun n hn => h2 n (h1 n hn)

theorem realizes_subReservoir_mono (s : List Nat) (A B : Nat -> Bool) (x : Nat -> Bool)
    (hsub : SubReservoir A B) (hr : Realizes s A x) : Realizes s B x := by
  refine And.intro hr.1 ?_
  intro n hn
  cases hr.2 n hn with
  | inl hs => exact Or.inl hs
  | inr hA => exact Or.inr (hsub n hA)

theorem subreal_preserves_upper (s : List Nat) (A : Nat -> Bool) (x y : Nat -> Bool)
    (hxy : forall n : Nat, y n = true -> x n = true)
    (hy_empty : forall n : Nat, n ∈ s -> y n = true)
    (hx : Realizes s A x) : Realizes s A y := by
  refine And.intro hy_empty ?_
  intro n hyn
  exact hx.2 n (hxy n hyn)

theorem eqAbove_refl (N : Nat) (g : Nat -> Nat) : EqAbove N g g :=
  fun _ _ => rfl

theorem eqAbove_symm (N : Nat) (g h : Nat -> Nat) (hgh : EqAbove N g h) :
    EqAbove N h g :=
  fun n hn => (hgh n hn).symm

theorem eqAbove_trans (N : Nat) (f g h : Nat -> Nat)
    (h1 : EqAbove N f g) (h2 : EqAbove N g h) : EqAbove N f h :=
  fun n hn => Eq.trans (h1 n hn) (h2 n hn)

theorem eqAbove_lift (N M : Nat) (hNM : N <= M) (g h : Nat -> Nat) (hgh : EqAbove N g h) :
    EqAbove M g h :=
  fun n hn => hgh n (Nat.le_trans hNM hn)

theorem eqAbove_fixpoint (N : Nat) (g h : Nat -> Nat) (hgh : EqAbove N g h) (n : Nat) (hn : N <= n) :
    g n = h n :=
  hgh n hn

theorem pullRes_id (A : Nat -> Bool) (n : Nat) :
    pullRes (fun k => k) A n = A n := rfl

theorem pullRes_comp (f g : Nat -> Nat) (A : Nat -> Bool) (n : Nat) :
    pullRes f (pullRes g A) n = pullRes (fun k => g (f k)) A n := rfl

theorem pullRes_subReservoir (ginv : Nat -> Nat) (A B : Nat -> Bool)
    (hsub : SubReservoir A B) : SubReservoir (pullRes ginv A) (pullRes ginv B) :=
  fun n hn => hsub (ginv n) hn

theorem pure_decision_witness (p : Bool) : p = true \/ p = false := by
  cases p with
  | true => exact Or.inl rfl
  | false => exact Or.inr rfl

theorem intervalLeft_le (lo n : Nat) (h : lo <= n) : intervalLeft lo n = lo := by
  change (if Nat.ble lo n then lo else n) = lo
  have hb : Nat.ble lo n = true := Nat.ble_eq_true_of_le h
  rw [hb]
  rfl

theorem intervalRight_ge (n hi : Nat) (h : n + 1 <= hi) : intervalRight n hi = hi := by
  change (if Nat.ble (n + 1) hi then hi else n + 1) = hi
  have hb : Nat.ble (n + 1) hi = true := Nat.ble_eq_true_of_le h
  rw [hb]
  rfl

theorem intervalLeft_self (n : Nat) : intervalLeft n n = n := by
  have h : n <= n := Nat.le_refl n
  exact intervalLeft_le n n h

theorem interval_nonempty (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem direct_ext_stem_invariant (s : List Nat) (n : Nat) (h : n ∈ s) : n ∈ s := h

end MathiasForcingHyperfiniteness
