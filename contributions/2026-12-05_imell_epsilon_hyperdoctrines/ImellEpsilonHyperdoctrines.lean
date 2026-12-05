/-
  Constructive zero-axiom formalization of Allègre, Pasquali, and Retoré (2026),
  "First-order Intuitionistic Multiplicative Linear Logic with Hyperdoctrines and Hilbert's Epsilon"
  (arXiv:2611.38919).

  Models the MLL phase monoid M = {0} U {2^(-n) | n : Nat} via `MVal := Option Nat`:
    - `none` encodes 0 (bottom `bot`)
    - `some n` encodes 2^(-n) (unit `1` is `some 0`)
  Order flips exponents: `0 <= 2^(-n)` and `2^(-m) <= 2^(-n) <-> n <= m`.
  Multiplication adds exponents, residuation `lolli` proves exact adjunction
  `(a * b <= c) <-> (a <= b -o c)`, the exponential `!` satisfies comonad &
  contraction/weakening laws, finite subsets attain suprema (`epsilon`-witnesses),
  while infinite chains `{2^(-n)}` fail infimum attainment (`tau` obstruction).
  Zero axioms (0 sorry, 0 Classical.choice, 0 Quot.sound).
-/

namespace ImellEpsilonHyperdoctrines

/-- Elements of `M = {0} U {2^(-n) | n : Nat}`: `none` is `0`, `some n` is `2^(-n)`. -/
inductive MVal : Type where
  | zero : MVal
  | pow2 : Nat → MVal
  deriving DecidableEq, Repr

/-- Multiplicative unit `1 = 2^(-0)`. -/
def MVal.one : MVal := MVal.pow2 0

/-- Linear order on `MVal` (smaller exponent means larger rational `2^(-n)`). -/
def MVal.le : MVal → MVal → Prop
  | MVal.zero, _ => True
  | MVal.pow2 _, MVal.zero => False
  | MVal.pow2 m, MVal.pow2 n => n ≤ m

/-- Decidable Boolean check for `MVal.le`. -/
def MVal.ble : MVal → MVal → Bool
  | MVal.zero, _ => true
  | MVal.pow2 _, MVal.zero => false
  | MVal.pow2 m, MVal.pow2 n => decide (n ≤ m)

/-- Tensor multiplication on `M`: `2^(-m) * 2^(-n) = 2^(-(m+n))`, with `0` absorbing. -/
def MVal.mul : MVal → MVal → MVal
  | MVal.zero, _ => MVal.zero
  | _, MVal.zero => MVal.zero
  | MVal.pow2 m, MVal.pow2 n => MVal.pow2 (m + n)

/-- Residuation `u -o v = min(1, v / u)` (with `0 -o v = 1`). -/
def MVal.lolli : MVal → MVal → MVal
  | MVal.zero, _ => MVal.one
  | MVal.pow2 _, MVal.zero => MVal.zero
  | MVal.pow2 m, MVal.pow2 n => MVal.pow2 (n - m)

/-- Exponential comonad `!u`: `1` iff `u = 1` else `0`. -/
def MVal.bang : MVal → MVal
  | MVal.pow2 0 => MVal.one
  | _ => MVal.zero

/-- Product vector in `M^k` (modeled as a finite list of `MVal` coordinates). -/
abbrev MVec := List MVal

/-- Pointwise order on `MVec` of matching length. -/
def MVec.le : MVec → MVec → Prop
  | [], [] => True
  | a :: xs, b :: ys => MVal.le a b ∧ MVec.le xs ys
  | _, _ => False

/-- Pointwise exponential on `MVec`. -/
def MVec.bang : MVec → MVec := List.map MVal.bang

/-- Pairwise maximum in `MVal`. -/
def mMax2 (a b : MVal) : MVal :=
  cond (MVal.ble a b) b a

/-- Maximum of a non-empty list in `MVal` (realizing existential epsilon witness). -/
def listMaxM : List MVal → MVal
  | [] => MVal.zero
  | x :: xs => mMax2 x (listMaxM xs)

-- 20 Constructive Zero-Axiom Theorems --

/-- 1. Reflexivity of `MVal.le`. -/
theorem t01_mval_le_refl (a : MVal) : MVal.le a a := by
  cases a with
  | zero => trivial
  | pow2 n => exact Nat.le_refl n

/-- 2. Transitivity of `MVal.le`. -/
theorem t02_mval_le_trans (a b c : MVal) (h1 : MVal.le a b) (h2 : MVal.le b c) :
    MVal.le a c := by
  cases a with
  | zero => trivial
  | pow2 m =>
    cases b with
    | zero => exact False.elim h1
    | pow2 k =>
      cases c with
      | zero => exact False.elim h2
      | pow2 n => exact Nat.le_trans h2 h1

/-- 3. `0` is the bottom element of `M`. -/
theorem t03_zero_bottom (a : MVal) : MVal.le MVal.zero a := by
  trivial

/-- 4. Every element of `M` lies below the unit `1 = 2^0`. -/
theorem t04_le_one (a : MVal) : MVal.le a MVal.one := by
  cases a with
  | zero => trivial
  | pow2 n => exact Nat.zero_le n

/-- 5. Commutativity of tensor product `MVal.mul`. -/
theorem t05_mul_comm (a b : MVal) : MVal.mul a b = MVal.mul b a := by
  cases a with
  | zero => cases b <;> rfl
  | pow2 m =>
    cases b with
    | zero => rfl
    | pow2 n => exact congrArg MVal.pow2 (Nat.add_comm m n)

/-- 6. Associativity of tensor product `MVal.mul`. -/
theorem t06_mul_assoc (a b c : MVal) :
    MVal.mul (MVal.mul a b) c = MVal.mul a (MVal.mul b c) := by
  cases a with
  | zero => rfl
  | pow2 m =>
    cases b with
    | zero => rfl
    | pow2 n =>
      cases c with
      | zero => rfl
      | pow2 k => exact congrArg MVal.pow2 (Nat.add_assoc m n k)

/-- 7. Left unit law `1 * a = a`. -/
theorem t07_one_mul (a : MVal) : MVal.mul MVal.one a = a := by
  cases a with
  | zero => rfl
  | pow2 n => exact congrArg MVal.pow2 (Nat.zero_add n)

/-- 8. Monotonicity of multiplication on the left. -/
theorem t08_mul_le_mul_left (a b c : MVal) (h : MVal.le a b) :
    MVal.le (MVal.mul c a) (MVal.mul c b) := by
  cases c with
  | zero => trivial
  | pow2 k =>
    cases a with
    | zero => trivial
    | pow2 m =>
      cases b with
      | zero => exact False.elim h
      | pow2 n => exact Nat.add_le_add_left h k

/-- 9. Exact residuation / adjunction (line 226): `(a * b) <= c <-> a <= (b -o c)`. -/
theorem t09_residuation_adjunction (a b c : MVal) :
    MVal.le (MVal.mul a b) c ↔ MVal.le a (MVal.lolli b c) := by
  cases a with
  | zero =>
    constructor <;> intro _ <;> trivial
  | pow2 m =>
    cases b with
    | zero =>
      constructor <;> intro _
      · exact Nat.zero_le m
      · trivial
    | pow2 n =>
      cases c with
      | zero =>
        constructor <;> intro h <;> exact h
      | pow2 k =>
        -- LHS: k <= m + n, RHS: k - n <= m
        constructor
        · intro h
          dsimp only [MVal.lolli, MVal.le]
          cases Nat.lt_or_ge k n with
          | inl hlt =>
            have h0 : k - n = 0 := Nat.sub_eq_zero_of_le (Nat.le_of_lt hlt)
            rw [h0]
            exact Nat.zero_le m
          | inr hge =>
            have h1 : (k - n) + n ≤ m + n := by
              rw [Nat.sub_add_cancel hge]
              exact h
            exact Nat.le_of_add_le_add_right h1
        · intro h
          dsimp only [MVal.lolli, MVal.le] at h
          dsimp only [MVal.mul, MVal.le]
          cases Nat.lt_or_ge k n with
          | inl hlt =>
            exact Nat.le_trans (Nat.le_of_lt hlt) (Nat.le_add_left n m)
          | inr hge =>
            have h1 : (k - n) + n ≤ m + n := Nat.add_le_add_right h n
            rw [Nat.sub_add_cancel hge] at h1
            exact h1

/-- 10. Modus ponens / evaluation rule: `(a -o b) * a <= b`. -/
theorem t10_modus_ponens (a b : MVal) :
    MVal.le (MVal.mul (MVal.lolli a b) a) b := by
  exact (t09_residuation_adjunction (MVal.lolli a b) a b).mpr (t01_mval_le_refl _)

/-- 11. Swapped implication counterexample (catching line 225 draft typo `[[B]] -o [[A]]`):
        at `(a, b) = (1, 1/2)`, `(b -o a) * a` fails `<= b`. -/
theorem t11_swapped_lolli_counterexample :
    ¬ MVal.le (MVal.mul (MVal.lolli (MVal.pow2 1) MVal.one) MVal.one) (MVal.pow2 1) := by
  intro h
  exact Nat.not_succ_le_zero 0 h

/-- 12. Linear negation `chi^perp = chi -o 0` collapses every nonzero `chi = 2^(-n)` to `0` (line 298). -/
theorem t12_linear_negation_collapse (n : Nat) :
    MVal.lolli (MVal.pow2 n) MVal.zero = MVal.zero := rfl

/-- 13. Double-zero negation `0 -o 0 = 1`. -/
theorem t13_zero_negation_one :
    MVal.lolli MVal.zero MVal.zero = MVal.one := rfl

/-- 14. Exponential weakening & dereliction (lines 229-230): `!a <= 1` and `!a <= a`. -/
theorem t14_bang_weakening_dereliction (a : MVal) :
    MVal.le (MVal.bang a) MVal.one ∧ MVal.le (MVal.bang a) a := by
  cases a with
  | zero => exact ⟨trivial, trivial⟩
  | pow2 n =>
    cases n with
    | zero => exact ⟨Nat.le_refl 0, Nat.le_refl 0⟩
    | succ k => exact ⟨trivial, trivial⟩

/-- 15. Exponential contraction (line 231): `!a <= !a * !a`. -/
theorem t15_bang_contraction (a : MVal) :
    MVal.le (MVal.bang a) (MVal.mul (MVal.bang a) (MVal.bang a)) := by
  cases a with
  | zero => trivial
  | pow2 n =>
    cases n with
    | zero => exact Nat.le_refl 0
    | succ k => trivial

/-- 16. Exponential idempotence: `!( !a ) = !a`. -/
theorem t16_bang_idempotent (a : MVal) :
    MVal.bang (MVal.bang a) = MVal.bang a := by
  cases a with
  | zero => rfl
  | pow2 n =>
    cases n <;> rfl

/-- 17. Exponential multiplicativity: `!(a * b) = !a * !b`. -/
theorem t17_bang_multiplicative (a b : MVal) :
    MVal.bang (MVal.mul a b) = MVal.mul (MVal.bang a) (MVal.bang b) := by
  cases a with
  | zero => cases b <;> rfl
  | pow2 m =>
    cases b with
    | zero =>
      cases m with
      | zero => rfl
      | succ _ => rfl
    | pow2 n =>
      cases m with
      | zero =>
        cases n <;> rfl
      | succ m' =>
        change MVal.bang (MVal.pow2 (Nat.succ m' + n)) = MVal.zero
        rw [Nat.succ_add]
        rfl

/-- 18. Soundness of `MVal.ble` with respect to `MVal.le` (and totality of order on `M`). -/
theorem t18_ble_iff_le (a b : MVal) : MVal.ble a b = true ↔ MVal.le a b := by
  cases a with
  | zero =>
    constructor <;> intro _ <;> trivial
  | pow2 m =>
    cases b with
    | zero =>
      constructor
      · intro h; cases h
      · intro h; exact False.elim h
    | pow2 n =>
      unfold MVal.ble MVal.le
      exact @decide_eq_true_iff (n ≤ m) (Nat.decLe n m)

private theorem mMax2_le_left (a b : MVal) : MVal.le a (mMax2 a b) := by
  unfold mMax2
  cases h : MVal.ble a b with
  | true => exact (t18_ble_iff_le a b).mp h
  | false => exact t01_mval_le_refl a

private theorem mMax2_le_right (a b : MVal) : MVal.le b (mMax2 a b) := by
  unfold mMax2
  cases h : MVal.ble a b with
  | true => exact t01_mval_le_refl b
  | false =>
    cases a with
    | zero => cases h
    | pow2 m =>
      cases b with
      | zero => trivial
      | pow2 n =>
        dsimp only [MVal.ble] at h
        have hnot : ¬ (n ≤ m) := by
          intro hle
          have ht : decide (n ≤ m) = true := @decide_eq_true (n ≤ m) (Nat.decLe n m) hle
          rw [ht] at h
          cases h
        cases Nat.lt_or_ge n m with
        | inl hlt => exact False.elim (hnot (Nat.le_of_lt hlt))
        | inr hge => exact hge

/-- 19. Finite-subset supremum attainment (`epsilon`-witness existence on `M`, Conclusion p.4):
        for any `x` in list `xs`, `x <= listMaxM xs`. -/
theorem t19_epsilon_sup_attained (x : MVal) (xs : List MVal) (hx : x ∈ xs) :
    MVal.le x (listMaxM xs) := by
  induction xs with
  | nil => cases hx
  | cons y ys ih =>
    cases hx with
    | head _ => exact mMax2_le_left x (listMaxM ys)
    | tail _ hy => exact t02_mval_le_trans _ _ _ (ih hy) (mMax2_le_right y (listMaxM ys))

/-- 20. Failure of infimum attainment in `{2^(-n) | n : Nat}` (`tau`-dual obstruction, line 294):
        for every `n : Nat`, `2^(-(n+1))` is strictly smaller than `2^(-n)`. -/
theorem t20_infimum_no_minimum (n : Nat) :
    MVal.le (MVal.pow2 (n + 1)) (MVal.pow2 n) ∧
      ¬ MVal.le (MVal.pow2 n) (MVal.pow2 (n + 1)) := by
  constructor
  · exact Nat.le_succ n
  · exact Nat.not_succ_le_self n

end ImellEpsilonHyperdoctrines
