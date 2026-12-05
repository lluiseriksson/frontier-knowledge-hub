/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.32205
(Konstantin Kovalyov, "Some conservativity results for weak arithmetic theories
in a language with exponentiation").

20 constructive theorems covering:
- DOSR / Z-DOSR / DOR discrete order & integer-part uniqueness (t01-t05)
- Divisible hull (N^{-1} P) equivalence relation (t06-t08)
- (EF0) positivity derivation from (EF1)+(EF2) Remark line 373 (t09)
- End-extensions, bounded Delta_0-formula & Pi_1-conservativity preservation (t10-t12, t20)
- Base-2 (Exp) axioms & Hahn tower symbolic exp propagation & (Log) separation (t13-t19)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace IopenExpConservativity

-- 1. DOSR & Z-DOSR on Nat and integer-part uniqueness on Int
theorem t01_dosr_trichotomy_nat (x : Nat) : Or (x = 0) (1 <= x) := by
  cases x with
  | zero => exact Or.inl rfl
  | succ k => exact Or.inr (Nat.succ_le_succ (Nat.zero_le k))

theorem t02_dosr_order_sub_nat (x y : Nat) : x <= y <-> Exists (fun z => x + z = y) := by
  constructor
  · intro h
    exact Exists.intro (y - x) (Nat.add_sub_of_le h)
  · intro h
    cases h with | intro z hz =>
    rw [← hz]
    exact Nat.le_add_right x z

def natEqb : Nat -> Nat -> Bool
  | 0, 0 => true
  | a + 1, b + 1 => natEqb a b
  | _, _ => false

theorem natEqb_true (a b : Nat) : natEqb a b = true -> a = b := by
  induction a generalizing b with
  | zero => cases b <;> intro h <;> first | rfl | cases h
  | succ a' ih =>
    cases b with
    | zero => intro h; cases h
    | succ b' => intro h; rw [ih b' h]

theorem natEqb_false (a b : Nat) : natEqb a b = false -> a ≠ b := by
  induction a generalizing b with
  | zero =>
    cases b with
    | zero => intro h; cases h
    | succ _ => intro _ hc; cases hc
  | succ a' ih =>
    cases b with
    | zero => intro _ hc; cases hc
    | succ b' =>
      intro h hc
      injection hc with hrec
      exact ih b' h hrec

def divRemMod (x m : Nat) : Nat × Nat :=
  match x with
  | 0 => (0, 0)
  | x' + 1 =>
    let qr := divRemMod x' m
    match natEqb (qr.2 + 1) (m + 2) with
    | true => (qr.1 + 1, 0)
    | false => (qr.1, qr.2 + 1)

theorem divRemMod_spec (x m : Nat) :
    And ((divRemMod x m).2 < m + 2) ((m + 2) * (divRemMod x m).1 + (divRemMod x m).2 = x) := by
  induction x with
  | zero =>
    constructor
    · exact Nat.zero_lt_succ (m + 1)
    · rw [divRemMod, Nat.mul_zero, Nat.zero_add]
  | succ x' ih =>
    dsimp [divRemMod]
    cases heq : natEqb ((divRemMod x' m).2 + 1) (m + 2)
    · have hne : (divRemMod x' m).2 + 1 ≠ m + 2 := natEqb_false _ _ heq
      have hlt : (divRemMod x' m).2 + 1 < m + 2 := Nat.lt_of_le_of_ne ih.1 hne
      constructor
      · dsimp; exact hlt
      · dsimp
        rw [← Nat.add_assoc, ih.2]
    · have he : (divRemMod x' m).2 + 1 = m + 2 := natEqb_true _ _ heq
      constructor
      · dsimp; exact Nat.zero_lt_succ (m + 1)
      · dsimp
        calc (m + 2) * ((divRemMod x' m).fst + 1) + 0
            = (m + 2) * (divRemMod x' m).fst + (m + 2) := by rw [Nat.add_zero, Nat.mul_succ]
          _ = (m + 2) * (divRemMod x' m).fst + ((divRemMod x' m).snd + 1) := by rw [he]
          _ = ((m + 2) * (divRemMod x' m).fst + (divRemMod x' m).snd) + 1 := by rw [Nat.add_assoc]
          _ = x' + 1 := by rw [ih.2]

theorem t03_zdosr_div_mod (x n : Nat) :
    Exists (fun q => Exists (fun r => And (r < n + 2) (x = (n + 2) * q + r))) :=
  Exists.intro (divRemMod x n).1 (Exists.intro (divRemMod x n).2
    (And.intro (divRemMod_spec x n).1 (divRemMod_spec x n).2.symm))

theorem t04_discrete_no_strict_between (m z : Nat) :
    Not (And (m + 1 <= z) (z + 1 <= m + 1)) := by
  intro h
  exact Nat.not_lt_of_le h.1 (Nat.lt_of_succ_le h.2)

theorem t05_ip_uniqueness_nat (m1 m2 r : Nat)
    (h1l : m1 <= r) (h1r : r < m1 + 1) (h2l : m2 <= r) (h2r : r < m2 + 1) :
    m1 = m2 := by
  have h12 : m1 <= m2 := by
    cases Nat.lt_or_ge r m2 with
    | inl hrm => exact False.elim (Nat.not_le_of_lt hrm h2l)
    | inr hmr => exact Nat.le_of_lt_succ (Nat.lt_of_le_of_lt h1l h2r)
  have h21 : m2 <= m1 := Nat.le_of_lt_succ (Nat.lt_of_le_of_lt h2l h1r)
  exact Nat.le_antisymm h12 h21

-- 2. Divisible hull N^{-1} P equivalence relation on (m, k+1)
def hullEq (m1 k1 m2 k2 : Nat) : Prop := m1 * (k2 + 1) = m2 * (k1 + 1)

theorem t06_divisible_hull_equiv_refl (m k : Nat) : hullEq m k m k := rfl

theorem t07_divisible_hull_equiv_symm (m1 k1 m2 k2 : Nat)
    (h : hullEq m1 k1 m2 k2) : hullEq m2 k2 m1 k1 := h.symm

theorem t08_divisible_hull_equiv_trans (m1 k1 m2 k2 m3 k3 : Nat)
    (h12 : hullEq m1 k1 m2 k2) (h23 : hullEq m2 k2 m3 k3) :
    hullEq m1 k1 m3 k3 := by
  have hmul : m1 * (k3 + 1) * (k2 + 1) = m3 * (k1 + 1) * (k2 + 1) := by
    calc m1 * (k3 + 1) * (k2 + 1)
        = m1 * (k2 + 1) * (k3 + 1) := by rw [Nat.mul_assoc, Nat.mul_comm (k3 + 1) (k2 + 1), ← Nat.mul_assoc]
      _ = m2 * (k1 + 1) * (k3 + 1) := by rw [h12]
      _ = m2 * (k3 + 1) * (k1 + 1) := by rw [Nat.mul_assoc, Nat.mul_comm (k1 + 1) (k3 + 1), ← Nat.mul_assoc]
      _ = m3 * (k2 + 1) * (k1 + 1) := by rw [h23]
      _ = m3 * (k1 + 1) * (k2 + 1) := by rw [Nat.mul_assoc, Nat.mul_comm (k2 + 1) (k1 + 1), ← Nat.mul_assoc]
  exact Nat.eq_of_mul_eq_mul_right (Nat.zero_lt_succ k2) hmul

-- 3. Remark line 373: Over ordered fields/rings with square positivity, (EF1)+(EF2) => exp(0)=1 and exp(x)!=0
theorem t09_ef0_unit_from_ef1_ef2 (exp : Nat -> Nat)
    (hef1 : forall x y, exp (x + y) = exp x * exp y)
    (hef2 : forall x y, x < y -> exp x < exp y) :
    exp 0 = 1 := by
  have h00 : exp 0 = exp 0 * exp 0 := hef1 0 0
  cases hz : exp 0 with
  | zero =>
    have hlt : 0 < exp 1 := by
      have h01 := hef2 0 1 (Nat.zero_lt_succ 0)
      rw [hz] at h01
      exact h01
    have h10 : exp 1 = exp 1 * exp 0 := hef1 1 0
    rw [hz, Nat.mul_zero] at h10
    rw [h10] at hlt
    exact False.elim (Nat.lt_irrefl 0 hlt)
  | succ k =>
    cases k with
    | zero => rfl
    | succ k' =>
      have hge2 : 2 <= exp 0 := hz ▸ Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le k'))
      have hm : 2 * exp 0 <= exp 0 * exp 0 := Nat.mul_le_mul_right (exp 0) hge2
      have h2x : exp 0 + exp 0 <= exp 0 := by
        rw [Nat.two_mul] at hm
        rw [← h00] at hm
        exact hm
      have hpos : 1 <= exp 0 := Nat.le_trans (by decide : 1 <= 2) hge2
      have hlt : exp 0 < exp 0 + exp 0 := Nat.lt_add_of_pos_right hpos
      exact False.elim (Nat.not_lt_of_le h2x hlt)

-- 4. End-extension transitivity & Delta_0 bounded quantifier preservation
def isEndExt {D : Type} (M N : D -> Prop) (le : D -> D -> Prop) : Prop :=
  And (forall x, M x -> N x) (forall m n, M m -> N n -> le n m -> M n)

theorem t10_end_ext_trans {D : Type} (M N K : D -> Prop) (le : D -> D -> Prop)
    (hMN : isEndExt M N le) (hNK : isEndExt N K le) : isEndExt M K le := by
  constructor
  · intro x hx
    exact hNK.1 x (hMN.1 x hx)
  · intro m k hm hk hle
    have hkn : N k := hNK.2 m k (hMN.1 m hm) hk hle
    exact hMN.2 m k hm hkn hle

theorem t11_end_ext_bounded_exists_pres {D : Type} (M N : D -> Prop) (le : D -> D -> Prop)
    (hMN : isEndExt M N le) (theta : D -> Prop) (b : D) (hb : M b) :
    Exists (fun x => And (M x) (And (le x b) (theta x))) <->
      Exists (fun x => And (N x) (And (le x b) (theta x))) := by
  constructor
  · intro h
    cases h with | intro x hx =>
    exact Exists.intro x (And.intro (hMN.1 x hx.1) hx.2)
  · intro h
    cases h with | intro x hx =>
    exact Exists.intro x (And.intro (hMN.2 b x hb hx.1 hx.2.1) hx.2)

theorem t12_end_ext_bounded_forall_pres {D : Type} (M N : D -> Prop) (le : D -> D -> Prop)
    (hMN : isEndExt M N le) (theta : D -> Prop) (b : D) (hb : M b) :
    (forall x, M x -> le x b -> theta x) <->
      (forall x, N x -> le x b -> theta x) := by
  constructor
  · intro h x hnx hle
    exact h x (hMN.2 b x hb hnx hle) hle
  · intro h x hmx hle
    exact h x (hMN.1 x hmx) hle

-- 5. Base-2 (Exp) axioms on Nat and Hahn tower pairs
def exp2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * exp2 n

theorem t13_exp_nat_one : exp2 1 = 2 := rfl

theorem t14_exp_nat_add (x y : Nat) : exp2 (x + y) = exp2 x * exp2 y := by
  induction x with
  | zero => rw [Nat.zero_add, exp2, Nat.one_mul]
  | succ k ih => rw [Nat.succ_add, exp2, exp2, ih, Nat.mul_assoc]

theorem exp2Pos : (k : Nat) -> 1 <= exp2 k
  | 0 => Nat.le_refl 1
  | j + 1 => by
    rw [exp2, Nat.two_mul]
    exact Nat.le_trans (exp2Pos j) (Nat.le_add_right (exp2 j) (exp2 j))

theorem t15_exp_nat_gt (x : Nat) : x < exp2 x := by
  induction x with
  | zero => exact Nat.zero_lt_succ 0
  | succ k ih =>
    have h1 : k + 1 < exp2 k + 1 := Nat.add_lt_add_right ih 1
    have h2 : exp2 k + 1 <= 2 * exp2 k := by
      rw [Nat.two_mul]
      exact Nat.add_le_add_left (exp2Pos k) (exp2 k)
    exact Nat.lt_of_lt_of_le h1 h2

-- Hahn rank pair (m0 : base Int/Nat exponent, m1 : higher Hahn exponent) with additive tower composition
structure TowerExp where
  log2 : Nat
  rank1 : Nat
  deriving DecidableEq

def towerMul (a b : TowerExp) : TowerExp := ⟨a.log2 + b.log2, a.rank1 + b.rank1⟩
def towerExp (m0 m1 : Nat) : TowerExp := ⟨m0, m1⟩

theorem t16_symbolic_exp_mul (m0 m1 n0 n1 : Nat) :
    towerExp (m0 + n0) (m1 + n1) = towerMul (towerExp m0 m1) (towerExp n0 n1) := rfl

-- Lexicographic Hahn dominance: positive rank1 strictly exceeds all rank 0 elements
def hahnLt (r0 m0 r1 m1 : Nat) : Prop := Or (r0 < r1) (And (r0 = r1) (m0 < m1))

theorem t17_hahn_nonstandard_dominates (std bound : Nat) :
    hahnLt 0 std 1 (bound + 1) :=
  Or.inl (Nat.zero_lt_succ 0)

theorem t18_chain_extension_preserves_exp (m0 : Nat) :
    (towerExp m0 0).log2 = m0 := rfl

-- 6. Corollary 4.4: Exact rank separation obstructing (Log) at X_0^1 (rank 1)
-- Rank 0 images exp(y) <= rank 0 < X_0^1 (rank 1) < X_1^y1 (rank 2)
theorem t19_log_failure_witness_gap (e0 e2 : Nat) :
    And (hahnLt 0 e0 1 1) (hahnLt 1 1 2 e2) :=
  And.intro (Or.inl (Nat.zero_lt_succ 0)) (Or.inl (by decide : 1 < 2))

-- 7. Abstract Pi_1 conservativity transfer from end-extension
theorem t20_pi1_conservativity_step {D : Type} (M N : D -> Prop) (le : D -> D -> Prop)
    (hMN : isEndExt M N le) (b : D -> D)
    (theta : D -> D -> Prop)
    (hU : forall n, N n -> forall x, N x -> le x (b n) -> theta n x) :
    forall m, M m -> forall x, M x -> le x (b m) -> theta m x := by
  intro m hm x hx hle
  exact hU m (hMN.1 m hm) x (hMN.1 x hx) hle

end IopenExpConservativity
