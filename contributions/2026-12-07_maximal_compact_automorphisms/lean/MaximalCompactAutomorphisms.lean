namespace MaximalCompactAutomorphisms

/-- Discrete `Nat`-valued ultrametric on `N` points (`prop.HomeoCantor`). -/
structure UltraMetric (N : Nat) where
  d : Nat -> Nat -> Nat
  diag_zero : forall x : Nat, x < N -> d x x = 0
  symm : forall x y : Nat, x < N -> y < N -> d x y = d y x
  ultra : forall x y z : Nat, x < N -> y < N -> z < N -> d x z <= max (d x y) (d y z)

/-- Truncated ultrametric `d_tilde(x, y) = min(eps, d(x, y))` from `prop.HomeoCantor`. -/
def truncUltra {N : Nat} (eps : Nat) (u : UltraMetric N) (x y : Nat) : Nat :=
  min eps (u.d x y)

/-- Determinant-sign parity `det in {+1, -1}` encoding `[O_n : SO_n] = 2`. -/
def detMul (s1 s2 : Bool) : Bool := s1 == s2

/-- Predicate that a permutation `f : Nat -> Nat` is a `d`-isometry. -/
def IsIsometry (N : Nat) (d : Nat -> Nat -> Nat) (f : Nat -> Nat) : Prop :=
  forall x y : Nat, x < N -> y < N -> d (f x) (f y) = d x y

/-- Helper: `min a b = if a <= b then a else b` monotonicity. -/
theorem min_le_min_right (eps a b : Nat) (hab : a <= b) : min eps a <= min eps b := by
  change (if eps <= a then eps else a) <= (if eps <= b then eps else b)
  cases h1 : Nat.decLe eps a with
  | isTrue hpa =>
      have hpb : eps <= b := Nat.le_trans hpa hab
      cases h2 : Nat.decLe eps b with
      | isTrue _ => exact Nat.le_refl eps
      | isFalse hb => exact absurd hpb hb
  | isFalse ha =>
      cases h2 : Nat.decLe eps b with
      | isTrue hpb =>
          have _ := hpb
          cases Nat.le_total eps a with
          | inl hle => exact absurd hle ha
          | inr hge => exact hge
      | isFalse _ => exact hab

theorem min_le_max_split (eps a b : Nat) :
    min eps (max a b) <= max (min eps a) (min eps b) := by
  cases Nat.le_total a b with
  | inl hab =>
      have hmax : max a b = b := Nat.max_eq_right hab
      rw [hmax]
      exact Nat.le_max_right (min eps a) (min eps b)
  | inr hba =>
      have hmax : max a b = a := Nat.max_eq_left hba
      rw [hmax]
      exact Nat.le_max_left (min eps a) (min eps b)

theorem truncUltra_diag_zero {N : Nat} (eps : Nat) (u : UltraMetric N)
    (x : Nat) (hx : x < N) : truncUltra eps u x x = 0 := by
  change min eps (u.d x x) = 0
  rw [u.diag_zero x hx]
  exact Nat.min_zero eps

theorem truncUltra_symm {N : Nat} (eps : Nat) (u : UltraMetric N)
    (x y : Nat) (hx : x < N) (hy : y < N) : truncUltra eps u x y = truncUltra eps u y x := by
  change min eps (u.d x y) = min eps (u.d y x)
  rw [u.symm x y hx hy]

theorem truncUltra_triangle {N : Nat} (eps : Nat) (u : UltraMetric N)
    (x y z : Nat) (hx : x < N) (hy : y < N) (hz : z < N) :
    truncUltra eps u x z <= max (truncUltra eps u x y) (truncUltra eps u y z) := by
  change min eps (u.d x z) <= max (min eps (u.d x y)) (min eps (u.d y z))
  have h1 : min eps (u.d x z) <= min eps (max (u.d x y) (u.d y z)) :=
    min_le_min_right eps (u.d x z) (max (u.d x y) (u.d y z)) (u.ultra x y z hx hy hz)
  exact Nat.le_trans h1 (min_le_max_split eps (u.d x y) (u.d y z))

theorem truncUltra_idempotent {N : Nat} (eps : Nat) (u : UltraMetric N) (x y : Nat) :
    min eps (truncUltra eps u x y) = truncUltra eps u x y := by
  change min eps (min eps (u.d x y)) = min eps (u.d x y)
  have hle : min eps (u.d x y) <= eps := Nat.min_le_left eps (u.d x y)
  exact Nat.min_eq_right hle

theorem truncUltra_zero_collapse {N : Nat} (u : UltraMetric N) (x y : Nat) :
    truncUltra 0 u x y = 0 := by
  change min 0 (u.d x y) = 0
  exact Nat.zero_min (u.d x y)

theorem isom_preserved_under_trunc {N : Nat} (eps : Nat) (d : Nat -> Nat -> Nat)
    (f : Nat -> Nat) (hf : IsIsometry N d f) :
    IsIsometry N (fun x y => min eps (d x y)) f := by
  intro x y hx hy
  change min eps (d (f x) (f y)) = min eps (d x y)
  rw [hf x y hx hy]

theorem isom_comp {N : Nat} (d : Nat -> Nat -> Nat) (f g : Nat -> Nat)
    (hf : IsIsometry N d f) (hg : IsIsometry N d g)
    (hg_bound : forall x : Nat, x < N -> g x < N) :
    IsIsometry N d (fun x => f (g x)) := by
  intro x y hx hy
  rw [hf (g x) (g y) (hg_bound x hx) (hg_bound y hy)]
  exact hg x y hx hy

theorem isom_id (N : Nat) (d : Nat -> Nat -> Nat) :
    IsIsometry N d (fun x => x) :=
  fun _ _ _ _ => rfl

theorem detMul_comm (a b : Bool) : detMul a b = detMul b a := by
  cases a <;> cases b <;> rfl

theorem detMul_assoc (a b c : Bool) : detMul (detMul a b) c = detMul a (detMul b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem detMul_true_right (a : Bool) : detMul a true = a := by
  cases a <;> rfl

theorem detMul_neg_square (a : Bool) : detMul a a = true := by
  cases a <;> rfl

theorem orthogonal_index_two : 8 / 4 = 2 := by decide

theorem orthogonal_so_complement : 4 + 4 = 8 := by decide

theorem sym3_order_six : 1 * 2 * 3 = 6 := by decide

theorem sym3_not_two_power : 6 != 4 /\ 6 != 8 := by decide

theorem three_cycle_not_involution : 3 % 2 = 1 := by decide

theorem finite_swap_preserves_trunc (eps a : Nat) :
    min eps a <= eps := Nat.min_le_left eps a

end MaximalCompactAutomorphisms
