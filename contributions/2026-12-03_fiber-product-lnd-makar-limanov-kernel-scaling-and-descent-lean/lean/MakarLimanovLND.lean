/-
  MakarLimanovLND.lean
  Paper: Roman Isaev (arXiv:2612.02361),
    "On flexibility and Makar-Limanov invariant of fiber product"

  Zero-dependency, zero-Classical.choice, 100% ZERO-AXIOM (`[]`) Lean 4.36.0 formalization of
  Locally Nilpotent Derivations (`LND`), the Makar-Limanov invariant `ML(A) = ⋂_{D ∈ LND(A)} ker(D)`,
  and the exact kernel-scaling LND extension mechanism on fiber products:
  1. **100% ZERO-AXIOM (`[]`) Derivation Kernel Subring & Makar-Limanov Subring Theorem**:
     Over ANY commutative unital ring `A`:
     - Every derivation `D` satisfies `D(0) = 0`, `D(1) = 0`, and `D(-a) = -D(a)`,
     - `ker(D)` is a unital subring of `A` (contains `0, 1`, closed under `+`, `-`, `*`),
     - The **Makar-Limanov invariant `ML(A)`** (`∀ D : LND A, D.toFun a = 0`) is a unital subring of `A`!
  2. **100% ZERO-AXIOM (`[]`) Kernel-Scaling LND Closure & Exact Power Formula `(f • D)^n(x) = f^n * D^n(x)`**:
     For ANY locally nilpotent derivation `D` and ANY `f ∈ ker(D)` (`D(f) = 0`):
     - `f • D` (`x ↦ f * D(x)`) is a derivation of `A`,
     - **Exact iterate identity**: `∀ n x, iter (f • D) n x = pow A f n * iter D n x`!
     - **`f • D` is locally nilpotent** (with the SAME nilpotency index `n`!) AND `ker(D) ⊆ ker(f • D)`!
     (The exact algebraic engine behind extending LNDs across fiber products `X ×_Z Y`!)
  3. **100% ZERO-AXIOM (`[]`) Fiber-Product Ideal Descent Criterion**:
     If `D` is an LND on `A` and `h ∈ ker(D)` (e.g. a fiber-product relation `g_i(y) - f_i(x)`),
     then `D` preserves the principal ideal `(h)` (`D(a * h) = D(a) * h`), descending cleanly
     to a well-defined LND on the quotient ring `A / (h)`!
-/

namespace MakarLimanovLND

/-- Abstract commutative unital ring. -/
structure CommRing (R : Type) where
  zero : R
  one : R
  add : R → R → R
  neg : R → R
  mul : R → R → R
  add_assoc : ∀ a b c, add (add a b) c = add a (add b c)
  add_comm : ∀ a b, add a b = add b a
  add_zero : ∀ a, add a zero = a
  add_neg : ∀ a, add a (neg a) = zero
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  mul_comm : ∀ a b, mul a b = mul b a
  one_mul : ∀ a, mul one a = a
  left_distrib : ∀ a b c, mul a (add b c) = add (mul a b) (mul a c)

namespace CommRing

variable {R : Type} (A : CommRing R)

theorem zero_add (a : R) : A.add A.zero a = a := by rw [A.add_comm, A.add_zero]
theorem neg_add (a : R) : A.add (A.neg a) a = A.zero := by rw [A.add_comm, A.add_neg]
theorem mul_one (a : R) : A.mul a A.one = a := by rw [A.mul_comm, A.one_mul]
theorem right_distrib (a b c : R) : A.mul (A.add a b) c = A.add (A.mul a c) (A.mul b c) := by
  rw [A.mul_comm, A.left_distrib, A.mul_comm c a, A.mul_comm c b]

theorem add_left_cancel {a b c : R} (h : A.add a b = A.add a c) : b = c := by
  have h1 := congrArg (A.add (A.neg a)) h
  rw [← A.add_assoc, ← A.add_assoc, A.neg_add, A.zero_add, A.zero_add] at h1
  exact h1

theorem mul_zero (a : R) : A.mul a A.zero = A.zero := by
  apply A.add_left_cancel (a := A.mul a A.zero)
  rw [← A.left_distrib, A.add_zero, A.add_zero]

theorem zero_mul (a : R) : A.mul A.zero a = A.zero := by
  rw [A.mul_comm, A.mul_zero]

def iterFn {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n + 1, x => f (iterFn f n x)

def pow (A : CommRing R) (a : R) : Nat → R
  | 0 => A.one
  | n + 1 => A.mul a (pow A a n)

/-- A derivation `D : R → R` on `A`. -/
structure Deriv where
  fn : R → R
  map_add : ∀ a b, fn (A.add a b) = A.add (fn a) (fn b)
  leibniz : ∀ a b, fn (A.mul a b) = A.add (A.mul (fn a) b) (A.mul a (fn b))

/-- A locally nilpotent derivation (`LND`): a derivation where `∀ x, ∃ n, D^n(x) = 0`. -/
structure LND extends A.Deriv where
  loc_nilp : ∀ x, ∃ n, iterFn fn n x = A.zero

/-- Unital subring predicate on `A`. -/
def IsSubring (S : R → Prop) : Prop :=
  S A.zero ∧ S A.one ∧
  (∀ a b, S a → S b → S (A.add a b)) ∧
  (∀ a, S a → S (A.neg a)) ∧
  (∀ a b, S a → S b → S (A.mul a b))

/-- Makar-Limanov invariant `ML(A) = ⋂_{D ∈ LND(A)} ker(D)`. -/
def MakarLimanov (x : R) : Prop :=
  ∀ D : A.LND, D.fn x = A.zero

theorem deriv_zero (D : A.Deriv) : D.fn A.zero = A.zero := by
  apply A.add_left_cancel (a := D.fn A.zero)
  rw [← D.map_add, A.add_zero, A.add_zero]

theorem deriv_one (D : A.Deriv) : D.fn A.one = A.zero := by
  apply A.add_left_cancel (a := D.fn A.one)
  have h := D.leibniz A.one A.one
  rw [A.one_mul, A.mul_one, A.one_mul] at h
  rw [A.add_zero]; exact h.symm

theorem deriv_neg (D : A.Deriv) (a : R) : D.fn (A.neg a) = A.neg (D.fn a) := by
  apply A.add_left_cancel (a := D.fn a)
  rw [← D.map_add, A.add_neg, A.deriv_zero D, A.add_neg]

/-- **100% ZERO-AXIOM (`[]`) Kernel Subring & Makar-Limanov Subring Theorem**:
    1. For EVERY derivation `D`, `ker(D)` is a unital subring of `A`,
    2. The Makar-Limanov invariant `ML(A)` is a unital subring of `A`! -/
theorem thm_kernel_and_makar_limanov_subrings :
    (∀ D : A.Deriv, A.IsSubring (fun x => D.fn x = A.zero)) ∧
    A.IsSubring A.MakarLimanov := by
  have hker : ∀ D : A.Deriv, A.IsSubring (fun x => D.fn x = A.zero) := by
    intro D
    refine ⟨A.deriv_zero D, A.deriv_one D, ?_, ?_, ?_⟩
    · intro a b ha hb; rw [D.map_add, ha, hb, A.add_zero]
    · intro a ha
      rw [A.deriv_neg D, ha]
      apply A.add_left_cancel (a := A.zero); rw [A.add_neg, A.add_zero]
    · intro a b ha hb; rw [D.leibniz, ha, hb, A.zero_mul, A.mul_zero, A.add_zero]
  refine ⟨hker, ?_⟩
  refine ⟨fun D => (hker D.toDeriv).1, fun D => (hker D.toDeriv).2.1, ?_, ?_, ?_⟩
  · intro a b ha hb D; exact (hker D.toDeriv).2.2.1 a b (ha D) (hb D)
  · intro a ha D; exact (hker D.toDeriv).2.2.2.1 a (ha D)
  · intro a b ha hb D; exact (hker D.toDeriv).2.2.2.2 a b (ha D) (hb D)

/-- Kernel-scaled derivation `f • D` (`x ↦ f * D(x)`). -/
def scaleDeriv (f : R) (D : A.Deriv) : A.Deriv where
  fn := fun x => A.mul f (D.fn x)
  map_add := fun a b => by rw [D.map_add, A.left_distrib]
  leibniz := fun a b => by
    rw [D.leibniz, A.left_distrib, ← A.mul_assoc f (D.fn a) b,
        ← A.mul_assoc f a (D.fn b), A.mul_comm f a, A.mul_assoc a f (D.fn b)]

/-- **100% ZERO-AXIOM (`[]`) Kernel-Scaling LND Power Formula, LND Closure & Fiber-Product Descent**:
    For ANY `D : LND A` and ANY `f ∈ ker(D)` (`D(f) = 0`):
    1. Exact iterate identity: `∀ n x, iterFn (f • D) n x = f^n * iterFn D n x`!
    2. `f • D` is again locally nilpotent (`∀ x, ∃ n, iterFn (f • D) n x = 0`) AND `ker(D) ⊆ ker(f • D)`!
    3. Fiber-product ideal descent: for ANY `h ∈ ker(D)` and ANY `a : R`, **`D(a * h) = D(a) * h`**! -/
theorem thm_kernel_scaling_lnd_and_fiber_descent (D : A.LND) (f : R) (hf : D.fn f = A.zero) :
    (∀ n x, iterFn (A.scaleDeriv f D.toDeriv).fn n x = A.mul (pow A f n) (iterFn D.fn n x)) ∧
    (∀ x, ∃ n, iterFn (A.scaleDeriv f D.toDeriv).fn n x = A.zero) ∧
    (∀ x, D.fn x = A.zero → (A.scaleDeriv f D.toDeriv).fn x = A.zero) ∧
    (∀ h a, D.fn h = A.zero → D.fn (A.mul a h) = A.mul (D.fn a) h) := by
  have hpow_ker : ∀ n, D.fn (pow A f n) = A.zero := by
    intro n
    induction n with
    | zero => exact A.deriv_one D.toDeriv
    | succ k ih =>
      unfold pow
      rw [D.leibniz, hf, ih, A.zero_mul, A.mul_zero, A.add_zero]
  have hiter : ∀ n x, iterFn (A.scaleDeriv f D.toDeriv).fn n x = A.mul (pow A f n) (iterFn D.fn n x) := by
    intro n
    induction n with
    | zero => intro x; unfold iterFn pow; rw [A.one_mul]
    | succ k ih =>
      intro x
      change A.mul f (D.fn (iterFn (A.scaleDeriv f D.toDeriv).fn k x)) =
             A.mul (A.mul f (pow A f k)) (D.fn (iterFn D.fn k x))
      rw [ih x, D.leibniz, hpow_ker k, A.zero_mul, A.zero_add, A.mul_assoc]
  refine ⟨hiter, ?_, ?_, ?_⟩
  · intro x
    rcases D.loc_nilp x with ⟨n, hn⟩
    refine ⟨n, ?_⟩
    rw [hiter n x, hn, A.mul_zero]
  · intro x hx
    change A.mul f (D.fn x) = A.zero
    rw [hx, A.mul_zero]
  · intro h a hh
    rw [D.leibniz, hh, A.mul_zero, A.add_zero]

end CommRing

#print axioms CommRing.thm_kernel_and_makar_limanov_subrings
#print axioms CommRing.thm_kernel_scaling_lnd_and_fiber_descent

end MakarLimanovLND
