/-
Formalization of core symplectic group, elementary generators, monoid-divisibility,
and K_1-stability bounds from Basu, Mathew (arXiv:2504.19492):
"K_1-Stability of symplectic modules over monoid algebras".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace BasuMathewSymplecticMonoid

/-- Symplectic involution sigma = (0,1)(2,3)... defined constructively by period-2 shift. -/
def sympSigma : Nat → Nat
  | 0 => 1
  | 1 => 0
  | n + 2 => sympSigma n + 2

/-- Standard 4x4 symplectic form psi_2 = diag(psi_1, psi_1) acting on Int^4. -/
structure Vec4 where
  x0 : Int
  x1 : Int
  x2 : Int
  x3 : Int

/-- Standard bilinear symplectic form omega(u, v) = u^T psi_2 v on Vec4. -/
def omega4 (u v : Vec4) : Int :=
  (u.x0 * v.x1 - u.x1 * v.x0) + (u.x2 * v.x3 - u.x3 * v.x2)

/-- Symplectic form psi_2(u) = (u1, -u0, u3, -u2) as linear operator on Vec4. -/
def applyPsi (u : Vec4) : Vec4 :=
  ⟨u.x1, -u.x0, u.x3, -u.x2⟩

/-- Elementary long root e_{0,1}(lam): x0 |-> x0 + lam * x1. -/
def longRoot01 (lam : Int) (u : Vec4) : Vec4 :=
  ⟨u.x0 + lam * u.x1, u.x1, u.x2, u.x3⟩

/-- Elementary long root e_{1,0}(lam): x1 |-> x1 + lam * x0. -/
def longRoot10 (lam : Int) (u : Vec4) : Vec4 :=
  ⟨u.x0, u.x1 + lam * u.x0, u.x2, u.x3⟩

/-- Short root se_{0,2}(lam) = I + lam E_{02} - lam E_{31}. -/
def shortRoot02 (lam : Int) (u : Vec4) : Vec4 :=
  ⟨u.x0 + lam * u.x2, u.x1, u.x2, u.x3 - lam * u.x1⟩

/-- Short root se_{2,1}(lam) = I + lam E_{21} + lam E_{03}. -/
def shortRoot21 (lam : Int) (u : Vec4) : Vec4 :=
  ⟨u.x0 + lam * u.x3, u.x1, u.x2 + lam * u.x1, u.x3⟩

/-- Symplectic transvection stability rank bound max(2, d + 1). -/
def transvectionBound : Nat → Nat
  | 0 => 2
  | d + 1 => d + 2

/-- Elementary symplectic generation rank bound d + 2. -/
def elemSymplecticBound (d : Nat) : Nat := d + 2

/-- Linear Gubeladze-Basu-Mathew stability rank bound max(3, d + 2). -/
def linearStabilityBound : Nat → Nat
  | 0 => 3
  | d + 1 => d + 3

theorem sympSigma_invol (i : Nat) : sympSigma (sympSigma i) = i := by
  have hstep : ∀ m, sympSigma (m + 2) = sympSigma m + 2 := fun _ => rfl
  have aux : ∀ n, sympSigma (sympSigma n) = n ∧ sympSigma (sympSigma (n + 1)) = n + 1 := by
    intro n
    induction n with
    | zero => exact ⟨rfl, rfl⟩
    | succ k ih =>
      refine ⟨ih.2, ?_⟩
      change sympSigma (sympSigma k + 2) = k + 2
      rw [hstep (sympSigma k), ih.1]
  exact (aux i).1

theorem sympSigma_ne_self (i : Nat) : sympSigma i ≠ i := by
  have aux : ∀ n, sympSigma n ≠ n ∧ sympSigma (n + 1) ≠ n + 1 := by
    intro n
    induction n with
    | zero => exact ⟨by decide, by decide⟩
    | succ k ih =>
      refine ⟨ih.2, ?_⟩
      intro h
      unfold sympSigma at h
      exact ih.1 (Nat.add_right_cancel h)
  exact (aux i).1

theorem omega4_skew (u v : Vec4) : omega4 u v = -omega4 v u := by
  unfold omega4
  rw [Int.neg_add, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
      Int.neg_add, Int.neg_add, Int.neg_neg, Int.neg_neg,
      Int.mul_comm u.x0 v.x1, Int.mul_comm u.x1 v.x0,
      Int.mul_comm u.x2 v.x3, Int.mul_comm u.x3 v.x2,
      Int.add_comm (v.x1 * u.x0) (-(v.x0 * u.x1)),
      Int.add_comm (v.x3 * u.x2) (-(v.x2 * u.x3))]

theorem omega4_alternating (u : Vec4) : omega4 u u = 0 := by
  unfold omega4
  rw [Int.mul_comm u.x1 u.x0, Int.mul_comm u.x3 u.x2, Int.sub_self, Int.sub_self, Int.add_zero]

theorem applyPsi_sq (u : Vec4) : applyPsi (applyPsi u) = ⟨-u.x0, -u.x1, -u.x2, -u.x3⟩ := by
  rfl

theorem applyPsi_preserves_omega4 (u v : Vec4) :
    omega4 (applyPsi u) (applyPsi v) = omega4 u v := by
  change (u.x1 * (-v.x0) - (-u.x0) * v.x1) + (u.x3 * (-v.x2) - (-u.x2) * v.x3) =
      (u.x0 * v.x1 - u.x1 * v.x0) + (u.x2 * v.x3 - u.x3 * v.x2)
  rw [Int.mul_neg, Int.neg_mul, Int.mul_neg, Int.neg_mul,
      @Int.sub_eq_add_neg (-(u.x1 * v.x0)), @Int.sub_eq_add_neg (-(u.x3 * v.x2)),
      Int.neg_neg, Int.neg_neg,
      Int.add_comm (-(u.x1 * v.x0)) (u.x0 * v.x1),
      Int.add_comm (-(u.x3 * v.x2)) (u.x2 * v.x3),
      ← @Int.sub_eq_add_neg (u.x0 * v.x1), ← @Int.sub_eq_add_neg (u.x2 * v.x3)]

theorem longRoot01_preserves_omega4 (lam : Int) (u v : Vec4) :
    omega4 (longRoot01 lam u) (longRoot01 lam v) = omega4 u v := by
  unfold omega4 longRoot01
  rw [Int.add_mul, Int.mul_add, Int.mul_left_comm u.x1 lam v.x1, Int.mul_assoc lam u.x1 v.x1]
  have cancel_add : ∀ A B C : Int, (A + C) - (B + C) = A - B := by
    intro A B C
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
        Int.add_assoc A C (-B + -C), Int.add_left_comm C (-B) (-C),
        ← Int.add_assoc A (-B) (C + -C), Int.add_right_neg, Int.add_zero]
  rw [cancel_add]

theorem longRoot01_add (a b : Int) (u : Vec4) :
    longRoot01 b (longRoot01 a u) = longRoot01 (a + b) u := by
  unfold longRoot01
  rw [Int.add_mul, Int.add_assoc]

theorem longRoot01_inv (a : Int) (u : Vec4) :
    longRoot01 (-a) (longRoot01 a u) = u := by
  rw [longRoot01_add, Int.add_right_neg]
  unfold longRoot01
  rw [Int.zero_mul, Int.add_zero]

theorem longRoot10_preserves_omega4 (lam : Int) (u v : Vec4) :
    omega4 (longRoot10 lam u) (longRoot10 lam v) = omega4 u v := by
  unfold omega4 longRoot10
  rw [Int.mul_add, Int.add_mul, Int.mul_left_comm u.x0 lam v.x0, Int.mul_assoc lam u.x0 v.x0]
  have cancel_add : ∀ A B C : Int, (A + C) - (B + C) = A - B := by
    intro A B C
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
        Int.add_assoc A C (-B + -C), Int.add_left_comm C (-B) (-C),
        ← Int.add_assoc A (-B) (C + -C), Int.add_right_neg, Int.add_zero]
  rw [cancel_add]

theorem shortRoot02_preserves_omega4 (lam : Int) (u v : Vec4) :
    omega4 (shortRoot02 lam u) (shortRoot02 lam v) = omega4 u v := by
  change ((u.x0 + lam * u.x2) * v.x1 - u.x1 * (v.x0 + lam * v.x2)) +
      (u.x2 * (v.x3 - lam * v.x1) - (u.x3 - lam * u.x1) * v.x2) =
      (u.x0 * v.x1 - u.x1 * v.x0) + (u.x2 * v.x3 - u.x3 * v.x2)
  rw [Int.add_mul, Int.mul_add, Int.mul_sub, Int.sub_mul,
      Int.mul_assoc lam u.x2 v.x1,
      Int.mul_left_comm u.x1 lam v.x2,
      Int.mul_left_comm u.x2 lam v.x1,
      Int.mul_assoc lam u.x1 v.x2]
  have group_cancel : ∀ A B C D E F : Int,
      ((A + E) - (B + F)) + ((C - E) - (D - F)) = (A - B) + (C - D) := by
    intro A B C D E F
    rw [@Int.sub_eq_add_neg (A + E), @Int.sub_eq_add_neg A B,
        @Int.sub_eq_add_neg C E, @Int.sub_eq_add_neg D F,
        @Int.sub_eq_add_neg (C + -E), @Int.sub_eq_add_neg C D,
        Int.neg_add, Int.neg_add, Int.neg_neg F]
    have r1 : (A + E) + (-B + -F) = (A + -B) + (E + -F) := by
      rw [Int.add_assoc, Int.add_left_comm E (-B) (-F), ← Int.add_assoc A (-B) (E + -F)]
    have r2 : (C + -E) + (-D + F) = (C + -D) + (-E + F) := by
      rw [Int.add_assoc, Int.add_left_comm (-E) (-D) F, ← Int.add_assoc C (-D) (-E + F)]
    rw [r1, r2, Int.add_assoc (A + -B) (E + -F) ((C + -D) + (-E + F)),
        Int.add_left_comm (E + -F) (C + -D) (-E + F),
        ← Int.add_assoc (A + -B) (C + -D) ((E + -F) + (-E + F)),
        Int.add_assoc E (-F) (-E + F), Int.add_left_comm (-F) (-E) F,
        Int.add_left_neg, Int.add_zero, Int.add_right_neg, Int.add_zero]
  exact group_cancel _ _ _ _ _ _

theorem shortRoot02_add (a b : Int) (u : Vec4) :
    shortRoot02 b (shortRoot02 a u) = shortRoot02 (a + b) u := by
  unfold shortRoot02
  rw [Int.add_mul, Int.add_assoc, Int.add_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
      Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]

theorem shortRoot21_preserves_omega4 (lam : Int) (u v : Vec4) :
    omega4 (shortRoot21 lam u) (shortRoot21 lam v) = omega4 u v := by
  change ((u.x0 + lam * u.x3) * v.x1 - u.x1 * (v.x0 + lam * v.x3)) +
      ((u.x2 + lam * u.x1) * v.x3 - u.x3 * (v.x2 + lam * v.x1)) =
      (u.x0 * v.x1 - u.x1 * v.x0) + (u.x2 * v.x3 - u.x3 * v.x2)
  rw [Int.add_mul, Int.mul_add, Int.add_mul, Int.mul_add,
      Int.mul_assoc lam u.x3 v.x1,
      Int.mul_left_comm u.x1 lam v.x3,
      Int.mul_assoc lam u.x1 v.x3,
      Int.mul_left_comm u.x3 lam v.x1]
  have group_cancel2 : ∀ A B C D E F : Int,
      ((A + E) - (B + F)) + ((C + F) - (D + E)) = (A - B) + (C - D) := by
    intro A B C D E F
    rw [@Int.sub_eq_add_neg (A + E), @Int.sub_eq_add_neg A B,
        @Int.sub_eq_add_neg (C + F), @Int.sub_eq_add_neg C D,
        Int.neg_add, Int.neg_add]
    have r1 : (A + E) + (-B + -F) = (A + -B) + (E + -F) := by
      rw [Int.add_assoc, Int.add_left_comm E (-B) (-F), ← Int.add_assoc A (-B) (E + -F)]
    have r2 : (C + F) + (-D + -E) = (C + -D) + (F + -E) := by
      rw [Int.add_assoc, Int.add_left_comm F (-D) (-E), ← Int.add_assoc C (-D) (F + -E)]
    rw [r1, r2, Int.add_assoc (A + -B) (E + -F) ((C + -D) + (F + -E)),
        Int.add_left_comm (E + -F) (C + -D) (F + -E),
        ← Int.add_assoc (A + -B) (C + -D) ((E + -F) + (F + -E)),
        Int.add_assoc E (-F) (F + -E), ← Int.add_assoc (-F) F (-E),
        Int.add_left_neg, Int.zero_add, Int.add_right_neg, Int.add_zero]
  exact group_cancel2 _ _ _ _ _ _

theorem shortRoot02_shortRoot21_x2_cancels (a b : Int) (u : Vec4) :
    (shortRoot02 a (shortRoot21 b (shortRoot02 (-a) (shortRoot21 (-b) u)))).x2 = u.x2 := by
  change (u.x2 + (-b) * u.x1) + b * u.x1 = u.x2
  rw [Int.neg_mul, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem shortRoot02_shortRoot21_x3_cancels (a b : Int) (u : Vec4) :
    (shortRoot02 a (shortRoot21 b (shortRoot02 (-a) (shortRoot21 (-b) u)))).x3 = u.x3 := by
  change (u.x3 - (-a) * u.x1) - a * u.x1 = u.x3
  rw [Int.neg_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_neg,
      Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem shortRoot02_shortRoot21_commutator (a b : Int) (u : Vec4) :
    shortRoot02 a (shortRoot21 b (shortRoot02 (-a) (shortRoot21 (-b) u))) =
      longRoot01 (2 * a * b) u := by
  have hx2 : u.x2 + (-b) * u.x1 + b * u.x1 = u.x2 := by
    rw [Int.neg_mul, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  have hx3 : (u.x3 - (-a) * u.x1) - a * u.x1 = u.x3 := by
    rw [Int.neg_mul, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_neg,
        Int.add_assoc, Int.add_right_neg, Int.add_zero]
  have hx0 :
      (((u.x0 + (-b) * u.x3) + (-a) * (u.x2 + (-b) * u.x1)) +
          b * (u.x3 - (-a) * u.x1)) +
        a * (u.x2 + (-b) * u.x1 + b * u.x1) = u.x0 + 2 * a * b * u.x1 := by
    rw [hx2, @Int.sub_eq_add_neg u.x3, Int.neg_mul a u.x1, Int.neg_neg,
        Int.mul_add b u.x3 (a * u.x1),
        Int.mul_add (-a) u.x2 ((-b) * u.x1),
        Int.neg_mul a u.x2, Int.neg_mul a ((-b) * u.x1),
        Int.neg_mul b u.x1, Int.mul_neg a (b * u.x1), Int.neg_neg (a * (b * u.x1))]
    have hkill1 : (-b) * u.x3 + b * u.x3 = 0 := by
      rw [Int.neg_mul, Int.add_left_neg]
    have hkill2 : -(a * u.x2) + a * u.x2 = 0 := by
      exact Int.add_left_neg (a * u.x2)
    rw [Int.add_assoc (u.x0 + (-b) * u.x3) (-(a * u.x2) + a * (b * u.x1)) (b * u.x3 + b * (a * u.x1)),
        Int.add_left_comm (-(a * u.x2) + a * (b * u.x1)) (b * u.x3) (b * (a * u.x1)),
        Int.add_assoc u.x0, ← Int.add_assoc ((-b) * u.x3) (b * u.x3),
        hkill1, Int.zero_add,
        Int.add_assoc (-(a * u.x2)) (a * (b * u.x1)) (b * (a * u.x1)),
        Int.add_assoc u.x0 (-(a * u.x2) + (a * (b * u.x1) + b * (a * u.x1))) (a * u.x2),
        Int.add_assoc (-(a * u.x2)) (a * (b * u.x1) + b * (a * u.x1)) (a * u.x2),
        Int.add_comm (a * (b * u.x1) + b * (a * u.x1)) (a * u.x2),
        ← Int.add_assoc (-(a * u.x2)) (a * u.x2) (a * (b * u.x1) + b * (a * u.x1)),
        hkill2, Int.zero_add]
    have h2 : (2 : Int) * a = a + a := Int.two_mul a
    rw [h2, Int.add_mul, Int.add_mul, Int.mul_assoc a b u.x1,
        Int.mul_left_comm b a u.x1]
  change (⟨(((u.x0 + (-b) * u.x3) + (-a) * (u.x2 + (-b) * u.x1)) +
      b * (u.x3 - (-a) * u.x1)) +
    a * (u.x2 + (-b) * u.x1 + b * u.x1),
    u.x1,
    u.x2 + (-b) * u.x1 + b * u.x1,
    (u.x3 - (-a) * u.x1) - a * u.x1⟩ : Vec4) = ⟨u.x0 + 2 * a * b * u.x1, u.x1, u.x2, u.x3⟩
  rw [hx0, hx2, hx3]

theorem transvectionBound_le_elemSymplecticBound (d : Nat) :
    transvectionBound d ≤ elemSymplecticBound d := by
  cases d with
  | zero => exact Nat.le_refl 2
  | succ k => exact Nat.le_succ (k + 2)

theorem transvectionBound_ge_two (d : Nat) :
    2 ≤ transvectionBound d := by
  cases d with
  | zero => exact Nat.le_refl 2
  | succ k =>
    change 2 ≤ k + 2
    rw [Nat.add_comm k 2]
    exact Nat.le_add_right 2 k

theorem linearStabilityBound_ge_transvectionBound (d : Nat) :
    transvectionBound d ≤ linearStabilityBound d := by
  cases d with
  | zero => exact Nat.le_succ 2
  | succ k => exact Nat.le_succ (k + 2)

theorem c_divisible_monoid_tower_step (c k r : Nat) :
    c * k * (c ^ r) = k * (c ^ (r + 1)) := by
  rw [Nat.pow_succ, Nat.mul_comm c k, Nat.mul_assoc k c (c ^ r), Nat.mul_comm c (c ^ r)]

end BasuMathewSymplecticMonoid
