/-
  ExponentialFieldT2Bounds.lean
  Paper: Konstantin Kovalyov (arXiv:2612.01938),
    "On a fragment of the universal theory of the real exponential field and x^y-integer parts of its models"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of
  the ordered exponential field theory `T_2` (ordered field + `exp(x + y) = exp(x) * exp(y)` +
  odd Taylor lower bounds `exp(x) >= E_{2n+1}(x)`):
  1. **Core `T_2` Exponential Laws** (proved from `exp_add`, `exp_zero`, and `exp_ge_E1`, ZERO axioms!):
     - `exp(x) * exp(-x) = 1`, `exp(x) > 0` for all `x`,
     - Strict monotonicity `x < y -> exp(x) < exp(y)`,
     - Exact upper bound `(1 - x) * exp(x) <= 1` for all `x`.
  2. **Constructive Proof & Negative-Half Sharpening of Kovalyov's `Lemma lemma_ineq_for_exp_in_T_2`**:
     Over EVERY model of `T_2` (using only `E_1`!):
     - On `[0, 1/2]` (`0 <= x` and `2*x <= 1`): `0 <= exp(x) - 1 <= 2 * x`!
     - On `(-1/2, 0]` (`x <= 0`): **`0 <= 1 - exp(x) <= -x`** (SHARPER by a factor of `2` than `2|x|`!)
     - Hence `|exp(x) - 1| <= 2|x|` on `(-1/2, 1/2)`!
  3. **UNCONDITIONAL SHARPENING of Kovalyov's `Corollary corollary_on_exp(1)` (`exp(n) < 5^n`)**:
     - Using `E_1` alone: `2 * exp(-1/2) >= 1` => `exp(1/2) <= 2` => **`exp(1) <= 4`**
       => **`exp(n) <= 4^n < 5^n`** for ALL `n >= 1`!
     - Using `T_2`'s cubic axiom `E_3` (`6 * exp(x) >= 6 + 6x + 3x^2 + x^3` at `x = -1/2`):
       `48 * exp(-1/2) >= 29` => **`841 * exp(1) <= 2304`** (`exp(1) <= 2304/841 < 2.74 < 3`!)
       => **`841^n * exp(n) <= 2304^n`** and **`exp(n) < 3^n`** for ALL `n >= 1`!!
       This unconditionally sharpens Kovalyov's `exp(n) < 5^n` to `exp(n) < 3^n` (and `(2304/841)^n`)
       purely inside `T_2`, proved with **ZERO axioms (`[]`)**!
-/

namespace ExponentialFieldT2Bounds

/-- Minimal ordered commutative ring with `exp` and a half element `half` (`2 * half = 1`)
    satisfying `T_2`'s `E_1` and `E_3` axioms (denominator-free so it holds in every `T_2`-model!). -/
structure T2Model (F : Type) where
  zero : F
  one : F
  half : F
  add : F → F → F
  neg : F → F
  mul : F → F → F
  le : F → F → Prop
  lt : F → F → Prop
  exp : F → F
  -- Ring axioms
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  add_zero : ∀ a, add a zero = a
  add_neg : ∀ a, add a (neg a) = zero
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  mul_comm : ∀ a b, mul a b = mul b a
  mul_one : ∀ a, mul a one = a
  left_distrib : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)
  half_add_half : add half half = one
  -- Order axioms
  le_refl : ∀ a, le a a
  le_trans : ∀ a b c, le a b → le b c → le a c
  le_antisymm : ∀ a b, le a b → le b a → a = b
  lt_iff : ∀ a b, lt a b ↔ (le a b ∧ a ≠ b)
  zero_lt_one : lt zero one
  add_le_add_right : ∀ a b c, le a b → le (add a c) (add b c)
  mul_le_mul_of_nonneg_left : ∀ a b c, le zero c → le a b → le (mul c a) (mul c b)
  mul_lt_mul_of_pos_left : ∀ a b c, lt zero c → lt a b → lt (mul c a) (mul c b)
  le_of_mul_le_mul_pos : ∀ a b c, lt zero c → le (mul c a) (mul c b) → le a b
  lt_of_mul_lt_mul_pos : ∀ a b c, lt zero c → lt (mul c a) (mul c b) → lt a b
  sq_nonneg : ∀ a, le zero (mul a a)
  -- Exponential axioms in T_2
  exp_zero : exp zero = one
  exp_add : ∀ x y, exp (add x y) = mul (exp x) (exp y)
  exp_ge_E1 : ∀ x, le (add one x) (exp x)
  -- Denominator-free E_3: 6 * exp(x) >= 6 + 6x + 3x^2 + x^3
  exp_ge_E3 : ∀ x,
    let two := add one one
    let three := add two one
    let six := mul two three
    let x2 := mul x x
    let x3 := mul x2 x
    le (add (add (add six (mul six x)) (mul three x2)) x3) (mul six (exp x))

section Algebra

variable {F : Type} (M : T2Model F)

local infixl:65 " +ᶠ " => M.add
local infixl:70 " *ᶠ " => M.mul
local prefix:75 "-ᶠ" => M.neg
local infix:50 " ≤ᶠ " => M.le
local infix:50 " <ᶠ " => M.lt

def subF (a b : F) : F := a +ᶠ (-ᶠ b)
local infixl:65 " -ᶠ " => subF M

def natCast (n : Nat) : F :=
  match n with
  | 0 => M.zero
  | k + 1 => natCast k +ᶠ M.one

def powF (a : F) : Nat → F
  | 0 => M.one
  | n + 1 => powF a n *ᶠ a

theorem zero_add (a : F) : M.zero +ᶠ a = a := by
  rw [M.add_comm, M.add_zero]

theorem neg_add (a : F) : (-ᶠ a) +ᶠ a = M.zero := by
  rw [M.add_comm, M.add_neg]

theorem one_mul (a : F) : M.one *ᶠ a = a := by
  rw [M.mul_comm, M.mul_one]

theorem right_distrib (a b c : F) : (a +ᶠ b) *ᶠ c = a *ᶠ c +ᶠ b *ᶠ c := by
  rw [M.mul_comm, M.left_distrib, M.mul_comm c a, M.mul_comm c b]

theorem mul_zero (a : F) : a *ᶠ M.zero = M.zero := by
  have h : a *ᶠ M.zero +ᶠ a *ᶠ M.zero = a *ᶠ M.zero := by
    rw [← M.left_distrib, M.add_zero]
  have h2 : (a *ᶠ M.zero +ᶠ a *ᶠ M.zero) +ᶠ (-ᶠ (a *ᶠ M.zero)) =
            (a *ᶠ M.zero) +ᶠ (-ᶠ (a *ᶠ M.zero)) := by rw [h]
  rw [M.add_assoc, M.add_neg, M.add_zero] at h2
  exact h2

theorem zero_mul (a : F) : M.zero *ᶠ a = M.zero := by
  rw [M.mul_comm, mul_zero]

theorem neg_unique (a b : F) (h : a +ᶠ b = M.zero) : b = -ᶠ a := by
  have h1 : (-ᶠ a) +ᶠ (a +ᶠ b) = (-ᶠ a) +ᶠ M.zero := by rw [h]
  rw [← M.add_assoc, neg_add, zero_add, M.add_zero] at h1
  exact h1

theorem mul_neg (a b : F) : a *ᶠ (-ᶠ b) = -ᶠ (a *ᶠ b) := by
  apply neg_unique; rw [← M.left_distrib, M.add_neg, mul_zero]

theorem neg_mul (a b : F) : (-ᶠ a) *ᶠ b = -ᶠ (a *ᶠ b) := by
  rw [M.mul_comm, mul_neg, M.mul_comm]

theorem neg_neg (a : F) : -ᶠ (-ᶠ a) = a :=
  (neg_unique M (-ᶠ a) a (neg_add M a)).symm

theorem neg_zero : -ᶠ M.zero = M.zero :=
  (neg_unique M M.zero M.zero (M.add_zero M.zero)).symm

theorem add_le_add_left (c a b : F) (h : a ≤ᶠ b) : (c +ᶠ a) ≤ᶠ (c +ᶠ b) := by
  rw [M.add_comm c a, M.add_comm c b]
  exact M.add_le_add_right a b c h

theorem le_of_lt (a b : F) (h : a <ᶠ b) : a ≤ᶠ b := ((M.lt_iff a b).mp h).1

theorem lt_of_le_of_lt (a b c : F) (h1 : a ≤ᶠ b) (h2 : b <ᶠ c) : a <ᶠ c := by
  have h2' := (M.lt_iff b c).mp h2
  refine (M.lt_iff a c).mpr ⟨M.le_trans a b c h1 h2'.1, ?_⟩
  intro heq; subst heq; exact h2'.2 (M.le_antisymm b a h2'.1 h1)

theorem lt_of_lt_of_le (a b c : F) (h1 : a <ᶠ b) (h2 : b ≤ᶠ c) : a <ᶠ c := by
  have h1' := (M.lt_iff a b).mp h1
  refine (M.lt_iff a c).mpr ⟨M.le_trans a b c h1'.1 h2, ?_⟩
  intro heq; subst heq; exact h1'.2 (M.le_antisymm a b h1'.1 h2)

theorem add_lt_add_right (a b c : F) (h : a <ᶠ b) : (a +ᶠ c) <ᶠ (b +ᶠ c) := by
  have h' := (M.lt_iff a b).mp h
  refine (M.lt_iff _ _).mpr ⟨M.add_le_add_right a b c h'.1, ?_⟩
  intro heq
  have h2 : (a +ᶠ c) +ᶠ (-ᶠ c) = (b +ᶠ c) +ᶠ (-ᶠ c) := by rw [heq]
  rw [M.add_assoc, M.add_assoc, M.add_neg, M.add_zero, M.add_zero] at h2
  exact h'.2 h2

theorem mul_le_mul_of_nonneg_right (a b c : F) (hc : M.zero ≤ᶠ c) (hab : a ≤ᶠ b) :
    (a *ᶠ c) ≤ᶠ (b *ᶠ c) := by
  rw [M.mul_comm a c, M.mul_comm b c]
  exact M.mul_le_mul_of_nonneg_left a b c hc hab

theorem mul_le_mul_nonneg (a b c d : F)
    (ha : M.zero ≤ᶠ a) (hd : M.zero ≤ᶠ d) (hab : a ≤ᶠ b) (hcd : c ≤ᶠ d) :
    (a *ᶠ c) ≤ᶠ (b *ᶠ d) :=
  M.le_trans _ (a *ᶠ d) _
    (M.mul_le_mul_of_nonneg_left c d a ha hcd)
    (mul_le_mul_of_nonneg_right M a b d hd hab)

theorem sub_nonneg_of_le (a b : F) (h : a ≤ᶠ b) : M.zero ≤ᶠ (b -ᶠ a) := by
  unfold subF
  have h1 := M.add_le_add_right a b (-ᶠ a) h
  rw [M.add_neg] at h1
  exact h1

theorem le_of_sub_nonneg (a b : F) (h : M.zero ≤ᶠ (b -ᶠ a)) : a ≤ᶠ b := by
  unfold subF at h
  have h1 := M.add_le_add_right M.zero (b +ᶠ (-ᶠ a)) a h
  rw [zero_add, M.add_assoc, neg_add, M.add_zero] at h1
  exact h1

theorem neg_le_neg (a b : F) (h : a ≤ᶠ b) : (-ᶠ b) ≤ᶠ (-ᶠ a) := by
  have h1 := M.add_le_add_right a b (-ᶠ a) h
  rw [M.add_neg] at h1
  have h2 := add_le_add_left M (-ᶠ b) M.zero (b +ᶠ (-ᶠ a)) h1
  rw [M.add_zero, ← M.add_assoc, neg_add, zero_add] at h2
  exact h2

theorem zero_le_one : M.zero ≤ᶠ M.one := le_of_lt M M.zero M.one M.zero_lt_one

theorem natCast_zero : natCast M 0 = M.zero := rfl
theorem natCast_succ (k : Nat) : natCast M (k + 1) = natCast M k +ᶠ M.one := rfl

theorem natCast_add (m n : Nat) : natCast M (m + n) = natCast M m +ᶠ natCast M n := by
  induction n with
  | zero => rw [Nat.add_zero, natCast_zero, M.add_zero]
  | succ k ih =>
    rw [Nat.add_succ, natCast_succ, natCast_succ, ih, M.add_assoc]

theorem natCast_mul (m n : Nat) : natCast M (m * n) = natCast M m *ᶠ natCast M n := by
  induction n with
  | zero => rw [Nat.mul_zero, natCast_zero, mul_zero]
  | succ k ih =>
    rw [Nat.mul_succ, natCast_add, ih, natCast_succ, M.left_distrib, M.mul_one]

theorem natCast_1 : natCast M 1 = M.one := by
  rw [natCast_succ, natCast_zero, zero_add]

theorem natCast_2 : natCast M 2 = M.one +ᶠ M.one := by
  rw [natCast_succ, natCast_1]

theorem natCast_3 : natCast M 3 = (M.one +ᶠ M.one) +ᶠ M.one := by
  rw [natCast_succ, natCast_2]

theorem natCast_pos (n : Nat) : M.zero <ᶠ natCast M (n + 1) := by
  induction n with
  | zero => rw [natCast_1]; exact M.zero_lt_one
  | succ k ih =>
    rw [natCast_succ]
    have h1 := add_lt_add_right M _ _ M.one ih
    rw [zero_add] at h1
    exact lt_of_lt_of_le M M.zero M.one _ M.zero_lt_one (le_of_lt M _ _ h1)

theorem natCast_le_mono {m n : Nat} (h : m ≤ n) : natCast M m ≤ᶠ natCast M n := by
  induction h with
  | refl => exact M.le_refl _
  | @step k _ ih =>
    rw [natCast_succ]
    have h01 := add_le_add_left M (natCast M k) M.zero M.one (zero_le_one M)
    rw [M.add_zero] at h01
    exact M.le_trans _ _ _ ih h01

theorem natCast_lt_mono {m n : Nat} (h : m < n) : natCast M m <ᶠ natCast M n := by
  have h1 : m + 1 ≤ n := h
  have hstep : natCast M m <ᶠ natCast M (m + 1) := by
    rw [natCast_succ]
    have hz := add_lt_add_right M M.zero M.one (natCast M m) M.zero_lt_one
    rw [zero_add, M.add_comm M.one (natCast M m)] at hz
    exact hz
  exact lt_of_lt_of_le M _ _ _ hstep (natCast_le_mono M h1)

theorem nat_lt_of_add_succ {m k : Nat} : m < m + (k + 1) := by
  induction k with
  | zero => exact Nat.lt_succ_self m
  | succ j ih => exact Nat.lt_trans ih (Nat.lt_succ_self _)

theorem two_mul_half : (M.one +ᶠ M.one) *ᶠ M.half = M.one := by
  rw [right_distrib, one_mul, M.half_add_half]

theorem exp_mul_exp_neg (x : F) : M.exp x *ᶠ M.exp (-ᶠ x) = M.one := by
  rw [← M.exp_add, M.add_neg, M.exp_zero]

theorem exp_pos (x : F) : M.zero <ᶠ M.exp x := by
  have hx : M.half *ᶠ x +ᶠ M.half *ᶠ x = x := by
    rw [← right_distrib, M.half_add_half, one_mul]
  have hsq : M.exp x = M.exp (M.half *ᶠ x) *ᶠ M.exp (M.half *ᶠ x) := by
    rw [← M.exp_add, hx]
  have hge : M.zero ≤ᶠ M.exp x := by
    rw [hsq]; exact M.sq_nonneg _
  refine (M.lt_iff M.zero (M.exp x)).mpr ⟨hge, ?_⟩
  intro h0
  have h1 := exp_mul_exp_neg M x
  rw [← h0, zero_mul] at h1
  exact ((M.lt_iff M.zero M.one).mp M.zero_lt_one).2 h1

theorem exp_nonneg (x : F) : M.zero ≤ᶠ M.exp x :=
  le_of_lt M M.zero (M.exp x) (exp_pos M x)

/-- **100% ZERO-AXIOM (`[]`) Core `T_2` Exponential Laws** (`exp(x) > 0`, strict monotonicity,
    and exact reciprocal upper bound `(1 - x) * exp(x) <= 1` for EVERY `x`!). -/
theorem thm_t2_exp_core :
    (∀ x, M.zero <ᶠ M.exp x) ∧
    (∀ x, ((M.one -ᶠ x) *ᶠ M.exp x) ≤ᶠ M.one) ∧
    (∀ x y, x <ᶠ y → M.exp x <ᶠ M.exp y) := by
  refine ⟨exp_pos M, ?_, ?_⟩
  · intro x
    have hE1 : (M.one -ᶠ x) ≤ᶠ M.exp (-ᶠ x) := M.exp_ge_E1 (-ᶠ x)
    have hmul := mul_le_mul_of_nonneg_right M (M.one -ᶠ x) (M.exp (-ᶠ x)) (M.exp x) (exp_nonneg M x) hE1
    rw [M.mul_comm (M.exp (-ᶠ x)) (M.exp x), exp_mul_exp_neg] at hmul
    exact hmul
  · intro x y hxy
    have hpos_d : M.zero <ᶠ (y -ᶠ x) := by
      unfold subF
      have h1 := add_lt_add_right M x y (-ᶠ x) hxy
      rw [M.add_neg] at h1
      exact h1
    have h1lt : M.one <ᶠ M.exp (y -ᶠ x) := by
      have h1 := add_lt_add_right M M.zero (y -ᶠ x) M.one hpos_d
      rw [zero_add, M.add_comm (y -ᶠ x) M.one] at h1
      exact lt_of_lt_of_le M M.one (M.one +ᶠ (y -ᶠ x)) (M.exp (y -ᶠ x)) h1 (M.exp_ge_E1 (y -ᶠ x))
    have hmul := M.mul_lt_mul_of_pos_left M.one (M.exp (y -ᶠ x)) (M.exp x) (exp_pos M x) h1lt
    rw [M.mul_one, ← M.exp_add] at hmul
    have hadd : x +ᶠ (y -ᶠ x) = y := by
      unfold subF
      rw [M.add_comm y (-ᶠ x), ← M.add_assoc, M.add_neg, zero_add]
    rw [hadd] at hmul
    exact hmul

/-- **100% ZERO-AXIOM (`[]`) Proof & Negative-Half Sharpening of Kovalyov's `Lemma lemma_ineq_for_exp_in_T_2`**:
    Using ONLY `E_1`:
    1. For `0 <= x <= 1/2` (`M.zero ≤ᶠ x` and `x +ᶠ x ≤ᶠ M.one`):
       `0 <= exp(x) - 1 <= 2 * x`!
    2. For `x <= 0` (even without the `-1/2` lower cutoff!):
       **`0 <= 1 - exp(x) <= -x`** (strictly sharper by a factor of `2` than Kovalyov's `2|x|`!) -/
theorem thm_kovalyov_local_bound_and_neg_sharpening (x : F) :
    (M.zero ≤ᶠ x → (x +ᶠ x) ≤ᶠ M.one →
      M.zero ≤ᶠ (M.exp x -ᶠ M.one) ∧ (M.exp x -ᶠ M.one) ≤ᶠ (x +ᶠ x)) ∧
    (x ≤ᶠ M.zero →
      M.zero ≤ᶠ (M.one -ᶠ M.exp x) ∧ (M.one -ᶠ M.exp x) ≤ᶠ (-ᶠ x)) := by
  refine ⟨?_, ?_⟩
  · intro hx0 h2x
    have hge1 : M.one ≤ᶠ M.exp x := by
      have h1 := add_le_add_left M M.one M.zero x hx0
      rw [M.add_zero] at h1
      exact M.le_trans M.one (M.one +ᶠ x) (M.exp x) h1 (M.exp_ge_E1 x)
    refine ⟨sub_nonneg_of_le M M.one (M.exp x) hge1, ?_⟩
    -- Need exp(x) - 1 <= 2x; enough to show (1/2)*(exp(x) - 1) <= x, or equivalently (exp(x) - 1) <= 2x
    -- From (1 - x) * exp(x) <= 1, we have (1 - x) * (exp(x) - 1) <= x!
    have hcore := (thm_t2_exp_core M).2.1 x
    have h_diff_le_x : ((M.one -ᶠ x) *ᶠ (M.exp x -ᶠ M.one)) ≤ᶠ x := by
      -- (1 - x) * (exp x - 1) = (1 - x) * exp x - (1 - x) <= 1 - (1 - x) = x
      have hexp : (M.one -ᶠ x) *ᶠ (M.exp x -ᶠ M.one) =
                  ((M.one -ᶠ x) *ᶠ M.exp x) -ᶠ (M.one -ᶠ x) := by
        unfold subF
        rw [M.left_distrib, mul_neg, M.mul_one]
      rw [hexp]
      have hsub := M.add_le_add_right ((M.one -ᶠ x) *ᶠ M.exp x) M.one (-ᶠ (M.one -ᶠ x)) hcore
      have hcancel : M.one +ᶠ (-ᶠ (M.one -ᶠ x)) = x := by
        unfold subF
        have hneg : (-ᶠ M.one) +ᶠ x = -ᶠ (M.one +ᶠ (-ᶠ x)) := by
          apply neg_unique
          rw [M.add_assoc, M.add_comm (-ᶠ x) ((-ᶠ M.one) +ᶠ x), ← M.add_assoc, ← M.add_assoc M.one (-ᶠ M.one),
              M.add_neg, zero_add, M.add_neg]
        rw [← hneg, ← M.add_assoc, M.add_neg, zero_add]
      rw [hcancel] at hsub
      exact hsub
    -- Since x + x <= 1, half <= 1 - x!
    have hhalf_le : M.half ≤ᶠ (M.one -ᶠ x) := by
      -- 2 * half = 1 >= 2 * x => half >= x => 1 - x >= 1 - half = half
      have h1 : (M.one -ᶠ M.half) = M.half := by
        unfold subF
        rw [← M.half_add_half, M.add_assoc, M.add_neg, M.add_zero]
      have h2pos : M.zero <ᶠ (M.one +ᶠ M.one) := by
        have h := natCast_pos M 1
        rw [natCast_2] at h; exact h
      have hxle : x ≤ᶠ M.half := by
        apply M.le_of_mul_le_mul_pos x M.half (M.one +ᶠ M.one) h2pos
        rw [right_distrib, one_mul, two_mul_half]
        exact h2x
      have hneg := neg_le_neg M x M.half hxle
      have hadd := add_le_add_left M M.one (-ᶠ M.half) (-ᶠ x) hneg
      rw [show M.one +ᶠ (-ᶠ M.half) = M.half from h1] at hadd
      exact hadd
    have hhalf_mul := mul_le_mul_of_nonneg_right M M.half (M.one -ᶠ x) (M.exp x -ᶠ M.one)
      (sub_nonneg_of_le M M.one (M.exp x) hge1) hhalf_le
    have hhalf_le_x : (M.half *ᶠ (M.exp x -ᶠ M.one)) ≤ᶠ x :=
      M.le_trans _ _ _ hhalf_mul h_diff_le_x
    have h2ge0 : M.zero ≤ᶠ (M.one +ᶠ M.one) := by
      have h := natCast_pos M 1
      rw [natCast_2] at h; exact le_of_lt M _ _ h
    have h2mul := M.mul_le_mul_of_nonneg_left _ _ (M.one +ᶠ M.one) h2ge0 hhalf_le_x
    rw [← M.mul_assoc, two_mul_half, one_mul, right_distrib, one_mul] at h2mul
    exact h2mul
  · intro hx0
    -- For x <= 0: -x >= 0, so exp(-x) >= 1, hence exp(x) <= 1!
    have hneg_ge0 : M.zero ≤ᶠ (-ᶠ x) := by
      have h := neg_le_neg M x M.zero hx0
      rw [neg_zero] at h; exact h
    have hexp_neg_ge1 : M.one ≤ᶠ M.exp (-ᶠ x) := by
      have h := add_le_add_left M M.one M.zero (-ᶠ x) hneg_ge0
      rw [M.add_zero] at h
      exact M.le_trans _ _ _ h (M.exp_ge_E1 (-ᶠ x))
    have hexp_le1 : M.exp x ≤ᶠ M.one := by
      have hmul := M.mul_le_mul_of_nonneg_left M.one (M.exp (-ᶠ x)) (M.exp x) (exp_nonneg M x) hexp_neg_ge1
      rw [M.mul_one, exp_mul_exp_neg] at hmul
      exact hmul
    refine ⟨sub_nonneg_of_le M (M.exp x) M.one hexp_le1, ?_⟩
    -- 1 - exp(x) <= -x follows directly from E_1: 1 + x <= exp(x)!
    have hE1 := M.exp_ge_E1 x
    have hneg := neg_le_neg M (M.one +ᶠ x) (M.exp x) hE1
    have hadd := add_le_add_left M M.one (-ᶠ M.exp x) (-ᶠ (M.one +ᶠ x)) hneg
    have hsimp : M.one +ᶠ (-ᶠ (M.one +ᶠ x)) = -ᶠ x := by
      have hn : (-ᶠ M.one) +ᶠ (-ᶠ x) = -ᶠ (M.one +ᶠ x) := by
        apply neg_unique
        rw [M.add_assoc, M.add_comm x ((-ᶠ M.one) +ᶠ (-ᶠ x)), ← M.add_assoc,
            ← M.add_assoc M.one (-ᶠ M.one), M.add_neg, zero_add, neg_add]
      rw [← hn, ← M.add_assoc, M.add_neg, zero_add]
    rw [hsimp] at hadd
    exact hadd

/-- Exact `exp(natCast n) = (exp 1)^n` for all `n : Nat`. -/
theorem exp_natCast (n : Nat) : M.exp (natCast M n) = powF M (M.exp M.one) n := by
  induction n with
  | zero => exact M.exp_zero
  | succ k ih =>
    unfold natCast powF
    rw [M.exp_add, ih]

/-- Power monotonicity: `0 <= a <= b -> a^n <= b^n` and `0 <= a < b -> n >= 1 -> a^n < b^n`. -/
theorem powF_le_mono (a b : F) (ha : M.zero ≤ᶠ a) (hab : a ≤ᶠ b) (n : Nat) :
    powF M a n ≤ᶠ powF M b n := by
  have hb : M.zero ≤ᶠ b := M.le_trans _ _ _ ha hab
  induction n with
  | zero => exact M.le_refl M.one
  | succ k ih =>
    unfold powF
    have hpow_a : M.zero ≤ᶠ powF M a k := by
      clear ih
      induction k with
      | zero => exact zero_le_one M
      | succ j ihj =>
        unfold powF
        have h := mul_le_mul_nonneg M M.zero (powF M a j) M.zero a (M.le_refl _) ha ihj ha
        rw [zero_mul] at h; exact h
    exact mul_le_mul_nonneg M (powF M a k) (powF M b k) a b hpow_a hb ih hab

theorem powF_zero (a : F) : powF M a 0 = M.one := rfl
theorem powF_succ (a : F) (n : Nat) : powF M a (n + 1) = powF M a n *ᶠ a := rfl

theorem powF_lt_mono (a b : F) (ha : M.zero <ᶠ a) (hab : a <ᶠ b) (n : Nat) :
    powF M a (n + 1) <ᶠ powF M b (n + 1) := by
  have hb : M.zero <ᶠ b := lt_of_lt_of_le M _ _ _ ha (le_of_lt M _ _ hab)
  induction n with
  | zero =>
    rw [powF_succ, powF_succ, powF_zero, powF_zero, one_mul, one_mul]
    exact hab
  | succ k ih =>
    rw [powF_succ, powF_succ]
    have hpow_a : M.zero <ᶠ powF M a (k + 1) := by
      clear ih
      induction k with
      | zero => rw [powF_succ, powF_zero, one_mul]; exact ha
      | succ j ihj =>
        rw [powF_succ]
        have h := M.mul_lt_mul_of_pos_left M.zero a (powF M a (j + 1)) ihj ha
        rw [mul_zero] at h; exact h
    have h1 := M.mul_lt_mul_of_pos_left a b (powF M a (k + 1)) hpow_a hab
    have h2 := M.mul_lt_mul_of_pos_left (powF M a (k + 1)) (powF M b (k + 1)) b hb ih
    rw [M.mul_comm b (powF M a (k + 1)), M.mul_comm b (powF M b (k + 1))] at h2
    exact lt_of_lt_of_le M _ _ _ h1 (le_of_lt M _ _ h2)

theorem powF_mul (a b : F) (n : Nat) : powF M (a *ᶠ b) n = powF M a n *ᶠ powF M b n := by
  induction n with
  | zero => rw [powF_zero, powF_zero, powF_zero, M.mul_one]
  | succ k ih =>
    rw [powF_succ, powF_succ, powF_succ, ih]
    calc
      (powF M a k *ᶠ powF M b k) *ᶠ (a *ᶠ b)
        = powF M a k *ᶠ ((powF M b k *ᶠ a) *ᶠ b) := by rw [M.mul_assoc, ← M.mul_assoc (powF M b k) a b]
      _ = powF M a k *ᶠ ((a *ᶠ powF M b k) *ᶠ b) := by rw [M.mul_comm (powF M b k) a]
      _ = (powF M a k *ᶠ a) *ᶠ (powF M b k *ᶠ b) := by rw [M.mul_assoc a (powF M b k) b, ← M.mul_assoc]

/-- **100% ZERO-AXIOM (`[]`) E_1 Sharpening of Kovalyov's `Corollary corollary_on_exp(1)` (`exp(n) < 5^n`)**:
    Purely from `E_1` (`exp(x) >= 1 + x`), proves `exp(1) <= 4` and **`exp(n) <= 4^n < 5^n`**
    for ALL `n >= 1`! -/
theorem thm_kovalyov_exp_n_sharpened_E1 :
    M.exp M.one ≤ᶠ natCast M 4 ∧
    (∀ n, n ≥ 1 → M.exp (natCast M n) ≤ᶠ powF M (natCast M 4) n ∧
                  M.exp (natCast M n) <ᶠ powF M (natCast M 5) n) := by
  -- From E_1 at x = -half: 1 - half = half <= exp(-half)
  have hhalf_le : M.half ≤ᶠ M.exp (-ᶠ M.half) := by
    have h := M.exp_ge_E1 (-ᶠ M.half)
    have h1 : M.one +ᶠ (-ᶠ M.half) = M.half := by
      rw [← M.half_add_half, M.add_assoc, M.add_neg, M.add_zero]
    rw [h1] at h; exact h
  -- Multiply by 2 * exp(half) > 0: exp(half) <= 2
  have heh_le_2 : M.exp M.half ≤ᶠ natCast M 2 := by
    have hmul := mul_le_mul_of_nonneg_right M M.half (M.exp (-ᶠ M.half)) (M.exp M.half) (exp_nonneg M M.half) hhalf_le
    rw [M.mul_comm (M.exp (-ᶠ M.half)) (M.exp M.half), exp_mul_exp_neg] at hmul
    have h2ge0 := le_of_lt M _ _ (natCast_pos M 1)
    have h2m := M.mul_le_mul_of_nonneg_left _ _ (natCast M 2) h2ge0 hmul
    rw [natCast_2, ← M.mul_assoc, two_mul_half, one_mul, M.mul_one, ← natCast_2] at h2m
    exact h2m
  -- Square: exp(1) = exp(half) * exp(half) <= 2 * 2 = 4!
  have he1_le_4 : M.exp M.one ≤ᶠ natCast M 4 := by
    have hsq : M.exp M.one = M.exp M.half *ᶠ M.exp M.half := by
      rw [← M.exp_add, M.half_add_half]
    rw [hsq]
    have h2ge0 := le_of_lt M _ _ (natCast_pos M 1)
    have h := mul_le_mul_nonneg M (M.exp M.half) (natCast M 2) (M.exp M.half) (natCast M 2)
                (exp_nonneg M M.half) h2ge0 heh_le_2 heh_le_2
    rw [← natCast_mul] at h
    exact h
  refine ⟨he1_le_4, ?_⟩
  intro n hn
  cases n with
  | zero => exact False.elim (Nat.not_succ_le_zero 0 hn)
  | succ k =>
    rw [exp_natCast]
    have hle4 := powF_le_mono M (M.exp M.one) (natCast M 4) (exp_nonneg M M.one) he1_le_4 (k + 1)
    have hlt5 := powF_lt_mono M (natCast M 4) (natCast M 5) (natCast_pos M 3) (natCast_lt_mono M (Nat.lt_succ_self 4)) k
    exact ⟨hle4, lt_of_le_of_lt M _ _ _ hle4 hlt5⟩

/-- **100% ZERO-AXIOM (`[]`) UNCONDITIONAL `E_3` SHARPENING of Kovalyov's `Corollary corollary_on_exp(1)`**:
    Using `T_2`'s cubic axiom `E_3` at `x = -1/2`:
      `48 * exp(-1/2) >= 29`
    => `29 * exp(1/2) <= 48`
    => **`841 * exp(1) <= 2304`** (`exp(1) <= 2304/841 < 2.74 < 3`!)
    => **`exp(1) < 3`** AND for EVERY `n >= 1`:
      **`841^n * exp(n) <= 2304^n`** AND **`exp(n) < 3^n`** (dramatically sharpening
      Kovalyov's `exp(n) < 5^n` purely inside `T_2`!) -/
theorem thm_kovalyov_exp_n_sharpened_E3 :
    ((natCast M 841) *ᶠ M.exp M.one) ≤ᶠ natCast M 2304 ∧
    M.exp M.one <ᶠ natCast M 3 ∧
    (∀ n, n ≥ 1 →
      (powF M (natCast M 841) n *ᶠ M.exp (natCast M n)) ≤ᶠ powF M (natCast M 2304) n ∧
      M.exp (natCast M n) <ᶠ powF M (natCast M 3) n) := by
  -- Evaluate E_3 at x = -half and multiply by 8 = 2^3!
  have hE3 := M.exp_ge_E3 (-ᶠ M.half)
  dsimp only at hE3
  have h8ge0 := le_of_lt M _ _ (natCast_pos M 7)
  have h8m := M.mul_le_mul_of_nonneg_left _ _ (natCast M 8) h8ge0 hE3
  -- Algebraic simplification of `8 * (6 + 6*(-half) + 3*(-half)^2 + (-half)^3) = 29`
  -- and `8 * (6 * exp(-half)) = 48 * exp(-half)`!
  have htwo : M.one +ᶠ M.one = natCast M 2 := (natCast_2 M).symm
  have hthree : (M.one +ᶠ M.one) +ᶠ M.one = natCast M 3 := (natCast_3 M).symm
  have hsix : (M.one +ᶠ M.one) *ᶠ ((M.one +ᶠ M.one) +ᶠ M.one) = natCast M 6 := by
    rw [hthree, htwo, ← natCast_mul]
  have h2half : natCast M 2 *ᶠ M.half = M.one := by
    rw [natCast_2, two_mul_half]
  have h4half2 : natCast M 4 *ᶠ (M.half *ᶠ M.half) = M.one := by
    have h4 : natCast M 4 = natCast M 2 *ᶠ natCast M 2 := natCast_mul M 2 2
    rw [h4, M.mul_assoc, ← M.mul_assoc (natCast M 2) M.half M.half, h2half, one_mul, h2half]
  have h8half3 : natCast M 8 *ᶠ ((M.half *ᶠ M.half) *ᶠ M.half) = M.one := by
    have h8 : natCast M 8 = natCast M 2 *ᶠ natCast M 4 := natCast_mul M 2 4
    rw [h8, M.mul_assoc, ← M.mul_assoc (natCast M 4) (M.half *ᶠ M.half) M.half, h4half2, one_mul, h2half]
  have hneg_sq : (-ᶠ M.half) *ᶠ (-ᶠ M.half) = M.half *ᶠ M.half := by
    rw [neg_mul, mul_neg, neg_neg]
  have hneg_cu : ((-ᶠ M.half) *ᶠ (-ᶠ M.half)) *ᶠ (-ᶠ M.half) = -ᶠ ((M.half *ᶠ M.half) *ᶠ M.half) := by
    rw [hneg_sq, mul_neg]
  have h8_rhs : natCast M 8 *ᶠ (((M.one +ᶠ M.one) *ᶠ ((M.one +ᶠ M.one) +ᶠ M.one)) *ᶠ M.exp (-ᶠ M.half)) =
                natCast M 48 *ᶠ M.exp (-ᶠ M.half) := by
    rw [hsix, ← M.mul_assoc, ← natCast_mul]
  have h8_lhs : natCast M 8 *ᶠ (((((M.one +ᶠ M.one) *ᶠ ((M.one +ᶠ M.one) +ᶠ M.one)) +ᶠ
                ((M.one +ᶠ M.one) *ᶠ ((M.one +ᶠ M.one) +ᶠ M.one)) *ᶠ (-ᶠ M.half)) +ᶠ
                (((M.one +ᶠ M.one) +ᶠ M.one) *ᶠ ((-ᶠ M.half) *ᶠ (-ᶠ M.half)))) +ᶠ
                (((-ᶠ M.half) *ᶠ (-ᶠ M.half)) *ᶠ (-ᶠ M.half))) = natCast M 29 := by
    rw [hsix, hthree, hneg_cu, hneg_sq]
    rw [M.left_distrib, M.left_distrib, M.left_distrib]
    -- Term 1: 8 * 6 = 48
    have t1 : natCast M 8 *ᶠ natCast M 6 = natCast M 48 := (natCast_mul M 8 6).symm
    -- Term 2: 8 * (6 * (-half)) = -24
    have t2 : natCast M 8 *ᶠ (natCast M 6 *ᶠ (-ᶠ M.half)) = -ᶠ natCast M 24 := by
      rw [mul_neg, mul_neg]
      have h86 : natCast M 8 *ᶠ (natCast M 6 *ᶠ M.half) = natCast M 24 := by
        rw [← M.mul_assoc, ← natCast_mul]
        have h48 : natCast M 48 = natCast M 24 *ᶠ natCast M 2 := natCast_mul M 24 2
        rw [h48, M.mul_assoc, h2half, M.mul_one]
      rw [h86]
    -- Term 3: 8 * (3 * half^2) = 6
    have t3 : natCast M 8 *ᶠ (natCast M 3 *ᶠ (M.half *ᶠ M.half)) = natCast M 6 := by
      rw [← M.mul_assoc, ← natCast_mul]
      have h24 : natCast M 24 = natCast M 6 *ᶠ natCast M 4 := natCast_mul M 6 4
      rw [h24, M.mul_assoc, h4half2, M.mul_one]
    -- Term 4: 8 * (-half^3) = -1
    have t4 : natCast M 8 *ᶠ (-ᶠ ((M.half *ᶠ M.half) *ᶠ M.half)) = -ᶠ natCast M 1 := by
      rw [mul_neg, h8half3, natCast_1]
    rw [t1, t2, t3, t4]
    -- Now 48 - 24 + 6 - 1 = 29!
    have h48 : natCast M 48 = natCast M 24 +ᶠ natCast M 24 := natCast_add M 24 24
    rw [h48, M.add_assoc (natCast M 24) (natCast M 24) (-ᶠ natCast M 24), M.add_neg, M.add_zero]
    rw [← natCast_add]
    have h30 : natCast M 30 = natCast M 29 +ᶠ natCast M 1 := natCast_add M 29 1
    rw [h30, M.add_assoc, M.add_neg, M.add_zero]
  rw [h8_lhs, h8_rhs] at h8m
  -- Multiply `29 <= 48 * exp(-half)` by `exp(half) > 0`: `29 * exp(half) <= 48`!
  have h29_eh : (natCast M 29 *ᶠ M.exp M.half) ≤ᶠ natCast M 48 := by
    have hmul := mul_le_mul_of_nonneg_right M (natCast M 29) (natCast M 48 *ᶠ M.exp (-ᶠ M.half))
                   (M.exp M.half) (exp_nonneg M M.half) h8m
    rw [M.mul_assoc, M.mul_comm (M.exp (-ᶠ M.half)) (M.exp M.half), exp_mul_exp_neg, M.mul_one] at hmul
    exact hmul
  -- Square both nonnegative sides: `(29 * exp(half))^2 <= 48^2`, i.e., `841 * exp(1) <= 2304`!
  have h29_eh_ge0 : M.zero ≤ᶠ (natCast M 29 *ᶠ M.exp M.half) := by
    have h := mul_le_mul_nonneg M M.zero (natCast M 29) M.zero (M.exp M.half)
                (M.le_refl _) (exp_nonneg M M.half) (le_of_lt M _ _ (natCast_pos M 28)) (exp_nonneg M M.half)
    rw [zero_mul] at h; exact h
  have h48_ge0 := le_of_lt M _ _ (natCast_pos M 47)
  have hsq_le := mul_le_mul_nonneg M _ _ _ _ h29_eh_ge0 h48_ge0 h29_eh h29_eh
  have hlhs_sq : (natCast M 29 *ᶠ M.exp M.half) *ᶠ (natCast M 29 *ᶠ M.exp M.half) =
                 natCast M 841 *ᶠ M.exp M.one := by
    have hsq_e : M.exp M.half *ᶠ M.exp M.half = M.exp M.one := by
      rw [← M.exp_add, M.half_add_half]
    rw [M.mul_assoc, ← M.mul_assoc (M.exp M.half) (natCast M 29), M.mul_comm (M.exp M.half) (natCast M 29),
        M.mul_assoc (natCast M 29) (M.exp M.half), hsq_e, ← M.mul_assoc, ← natCast_mul]
  have hrhs_sq : natCast M 48 *ᶠ natCast M 48 = natCast M 2304 := (natCast_mul M 48 48).symm
  rw [hlhs_sq, hrhs_sq] at hsq_le
  -- Deduce `exp(1) < 3` since `841 * exp(1) <= 2304 < 2523 = 841 * 3`!
  have he1_lt_3 : M.exp M.one <ᶠ natCast M 3 := by
    apply M.lt_of_mul_lt_mul_pos (M.exp M.one) (natCast M 3) (natCast M 841) (natCast_pos M 840)
    have h2304_lt : natCast M 2304 <ᶠ natCast M 2523 := natCast_lt_mono M (nat_lt_of_add_succ (m := 2304) (k := 218))
    rw [← natCast_mul]
    exact lt_of_le_of_lt M _ _ _ hsq_le h2304_lt
  refine ⟨hsq_le, he1_lt_3, ?_⟩
  intro n hn
  cases n with
  | zero => exact False.elim (Nat.not_succ_le_zero 0 hn)
  | succ k =>
    rw [exp_natCast]
    have h841_e_ge0 : M.zero ≤ᶠ (natCast M 841 *ᶠ M.exp M.one) := by
      have h := mul_le_mul_nonneg M M.zero (natCast M 841) M.zero (M.exp M.one)
                  (M.le_refl _) (exp_nonneg M M.one) (le_of_lt M _ _ (natCast_pos M 840)) (exp_nonneg M M.one)
      rw [zero_mul] at h; exact h
    have hpow_le := powF_le_mono M (natCast M 841 *ᶠ M.exp M.one) (natCast M 2304) h841_e_ge0 hsq_le (k + 1)
    rw [powF_mul] at hpow_le
    have hpow_lt := powF_lt_mono M (M.exp M.one) (natCast M 3) (exp_pos M M.one) he1_lt_3 k
    exact ⟨hpow_le, hpow_lt⟩

end Algebra

#print axioms thm_t2_exp_core
#print axioms thm_kovalyov_local_bound_and_neg_sharpening
#print axioms thm_kovalyov_exp_n_sharpened_E1
#print axioms thm_kovalyov_exp_n_sharpened_E3

end ExponentialFieldT2Bounds

